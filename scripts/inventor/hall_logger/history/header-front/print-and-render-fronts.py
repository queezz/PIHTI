from pathlib import Path
import numpy as np,trimesh,json,math,hashlib,inspect,cascadio
from PIL import Image,ImageDraw,ImageFont
from OCP.STEPControl import STEPControl_Reader
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform
from OCP.gp import gp_Trsf
from OCP.StlAPI import StlAPI_Writer
import pihti_dedup.mesh_render as mr
R=Path.cwd();S=Path(__file__).parent;O=R/'ElectronicsBox/esp32-current-logger';M=R.parent/(R.name+'-step');T=R/'stl/hall-current-logger-oled-fronts';T.mkdir(exist_ok=True);V=O/'review-views';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
check=json.loads((O/'hall-oled-fronts-fit-check.json').read_text());parts={x['file']:x for x in check['parts']};oldparts=json.loads((O/'hall-panel-print-source-check.json').read_text());oldcap=next(x for x in oldparts if x['file'].endswith('/LK-Hall-captive-key.ipt'));parts['LK-Hall-captive-key.ipt']={'sha256':oldcap['sha256'],'volume_mm3':oldcap['volume_mm3']}
face=np.array([[1,0,0],[0,0,1],[0,-1,0]]);up=np.array([[1,0,0],[0,0,-1],[0,1,0]])
items=[('LK-Hall-simple-oled-front-panel.ipt','hall-oled-fronts-simple-panel.stl',1,face,'Simple front: exterior down, four integral posts upward'),('LK-Hall-inward-front-panel.ipt','hall-oled-fronts-pcb-panel.stl',1,face,'PCB front: exterior down, key shoulders upward'),('LK-Hall-socketed-OLED-bezel.ipt','hall-oled-fronts-bezel.stl',1,face,'Bezel: broad front face down, cavity upward'),('LK-Hall-OLED-socket-standoff.ipt','hall-oled-fronts-upper-spacer.stl',2,up,'Upper supports: flat annular end down'),('LK-Hall-OLED-socket-standoff-lower.ipt','hall-oled-fronts-lower-spacer.stl',2,up,'Lower supports: flat annular end down'),('LK-Hall-socketed-captive-key.ipt','hall-oled-fronts-key.stl',3,up,'Tall captive caps: rear flange down'),('LK-Hall-inward-rear-panel.ipt','hall-oled-fronts-rear-nut-traps.stl',1,face,'Rear panel: exterior down, compact nut holders upward')]
manifest={'units':'mm','date':'2026-12-03','kit':'Corrected OLED fronts and compact XT60 nut traps','parts':[]};pictures=[]
for native,name,qty,rot,orientation in items:
 path=O/native;step=M/O.relative_to(R)/(native+'.step');meta=parts[native];assert sha(path)==meta['sha256'];rd=STEPControl_Reader();assert int(rd.ReadFile(str(step)))==1;rd.TransferRoots();shape=rd.OneShape();BRepMesh_IncrementalMesh(shape,.025,False,math.radians(5),True).Perform();wr=StlAPI_Writer();wr.ASCIIMode=False;tmp=S/('raw-'+name);assert wr.Write(shape,str(tmp));raw=trimesh.load_mesh(tmp,process=True);verts=raw.vertices@rot.T;lo=verts.min(0);hi=verts.max(0);tf=np.eye(4);tf[:3,:3]=rot;tf[:3,3]=[-(hi[0]+lo[0])/2,-(hi[1]+lo[1])/2,-lo[2]];tr=gp_Trsf();tr.SetValues(*tf[:3].reshape(-1).tolist());shape=BRepBuilderAPI_Transform(shape,tr,True).Shape();BRepMesh_IncrementalMesh(shape,.025,False,math.radians(5),True).Perform();target=T/name;assert wr.Write(shape,str(target));m=trimesh.load_mesh(target,process=True);m.merge_vertices(digits_vertex=5);assert m.is_watertight and m.is_winding_consistent and m.volume>0,name;err=abs(m.volume-meta['volume_mm3'])/meta['volume_mm3'];assert err<.005,(name,err);assert abs(m.bounds[0,2])<1e-4;bed=float(m.area_faces[np.all(abs(m.triangles[:,:,2])<1e-5,axis=1)].sum());assert bed>1
 manifest['parts'].append({'file':name,'quantity':qty,'source':path.relative_to(R).as_posix(),'source_sha256':sha(path),'step_sha256':sha(step),'stl_sha256':sha(target),'native_to_print_matrix_mm':tf.tolist(),'orientation':orientation,'native_volume_mm3':meta['volume_mm3'],'mesh_volume_mm3':float(m.volume),'relative_volume_error':err,'dimensions_mm':m.extents.tolist(),'bed_contact_area_mm2':bed,'watertight':True,'consistent_winding':True,'triangles':len(m.faces),'absolute_deflection_mm':.025,'angular_deflection_degrees':5});im=mr.render_triangles(m.triangles,size=650,ssaa=1,style=mr.Style(background=(244,246,249),base_color=(141,152,165)),eye_dir=(1,-1.3,1.4));pictures.append((im,name));print('PRINT VERIFIED',name,flush=True)
(T/'export-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n');canvas=Image.new('RGB',(1950,710*math.ceil(len(pictures)/3)),(244,246,249));draw=ImageDraw.Draw(canvas);font=ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',22)
for i,(im,label) in enumerate(pictures):x=(i%3)*650;y=(i//3)*710;canvas.paste(im,(x,y+40));draw.text((x+14,y+10),label,font=font,fill=(30,42,57))
canvas.save(T/'print-orientations.png')
code=inspect.getsource(mr.render_triangles).replace('    eye_dir=ISO_EYE,','    eye_dir=ISO_EYE,\n    colors=None,').replace('tris = _clean(np.asarray(tris, dtype=np.float32))','tris = np.asarray(tris, dtype=np.float32)').replace('base = np.asarray(style.base_color, dtype=np.float64)','base = np.asarray(colors, dtype=np.float64)').replace('intensity[:, None] * base[None, :]','intensity[:, None] * base');ns=dict(vars(mr));exec(code,ns);render=ns['render_triangles'];renders=[]
def draw_native(native,stem,eye,mode=None):
 step=M/O.relative_to(R)/(native+'.step');glb=S/(stem+'.glb');cascadio.step_to_glb(str(step),str(glb));scene=trimesh.load(glb,force='scene',process=False);tri=[];colors=[]
 for node in scene.graph.nodes_geometry:
  mat,gname=scene.graph[node];g=scene.geometry[gname]
  if not hasattr(g,'faces'):continue
  vertices=trimesh.transform_points(g.vertices,mat)*1000;bounds=np.array([vertices.min(0),vertices.max(0)]);ext=bounds[1]-bounds[0];center=bounds.mean(0)
  if mode=='stack' and (any(t in node for t in ['Inset OLED','Removable socketed','Finger key','Panel screw','Board and bezel']) or ext[0]>60 or abs(center[0])>28 or (ext[2]>40 and bounds[1,1]>13) or center[0]>15):continue
  if mode=='exploded' and abs(center[0])<25 and ext[0]<40 and ext[2]<40:vertices+=np.array([20,-8,0])
  tri.append(vertices[g.faces])
  if hasattr(g.visual,'material'):
   material=g.visual.material;color=getattr(material,'baseColorFactor',None)
   if color is None:color=getattr(material,'diffuse',[200,200,200,255])
   color=np.asarray(color)[:3]
   if color.max()<=1:color=color*255
   colors.append(np.tile(color,(len(g.faces),1)))
  else:colors.append(np.asarray(g.visual.face_colors)[:,:3])
 tris=np.concatenate(tri);cols=np.concatenate(colors);image=render(tris,size=1350,ssaa=1,style=mr.Style(background=(244,246,249)),eye_dir=eye,colors=cols);image.save(V/(stem+'.png'));renders.append({'native':native,'image':'review-views/'+stem+'.png','triangles':len(tris),'material_colors':len(np.unique(cols,axis=0)),'source_step_sha256':sha(step),'mode':mode or 'assembled'});print('RENDERED',stem,flush=True)
draw_native('LK-Hall-simple-oled-front-panel.ipt','hall-simple-four-posts-inside',(1,-2,1.3))
draw_native('Hall-simple-oled-display-module.iam','hall-simple-four-posts-exploded',(1,-2,1.4),'exploded')
draw_native('Hall-inward-display-module.iam','hall-socketed-headers-stack',(-1,.4,1),'stack')
draw_native('Hall-current-simple-oled.iam','hall-simple-direct-box',(1,-1.8,1.2))
draw_native('Hall-current-inward-trial.iam','hall-socketed-front-box',(1,-1.8,1.2))
draw_native('Hall-inward-rear-module.iam','hall-xt60-compact-nut-traps',(1,-2,1.3))
(O/'hall-oled-fronts-render-check.json').write_text(json.dumps(renders,indent=2)+'\n')
