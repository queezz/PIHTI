from pathlib import Path
import comtypes.client,math
from comtypes.gen import Inventor as C
R=Path.cwd();O=R/'ElectronicsBox/esp32-current-logger';app=comtypes.client.GetActiveObject('Inventor.Application',dynamic=True);tg=app.TransientGeometry
def doc(p):
 p=Path(p);d=next((d for d in app.Documents if d.FullFileName==str(p)),None) or app.Documents.Open(str(p),False)
 assert Path(d.FullFileName)==p,(p,d.FullFileName)
 return d
def col(items,kind='Object'):
 c=getattr(app.TransientObjects,'Create'+kind+'Collection')()
 for x in items:c.Add(x)
 return c
def health(d):
 assert d.Update2(False),d.DisplayName
 assert all(not r.ReferenceMissing for r in d.ReferencedDocumentDescriptors),d.DisplayName
 bad=[(f.Name,int(f.HealthStatus)) for f in d.ComponentDefinition.Features if f.HealthStatus not in [11778,11784]]
 try:bad += [(c.Name,int(c.HealthStatus)) for c in d.ComponentDefinition.Constraints if c.HealthStatus not in [11778,11784]]
 except NameError:pass
 assert not bad,(d.DisplayName,bad)
def save(d):
 health(d)
 try:d.Save2(False)
 except Exception:d.SaveAs(d.FullFileName,False)
 assert Path(d.FullFileName).is_file()
 print('SAVED',Path(d.FullFileName).name,flush=True)
def copy(src,new):
 target=O/new;assert not target.exists(),new
 doc(O/src).SaveAs(str(target),True);assert target.exists(),new
 d=doc(target)
 d.PropertySets.Item('Design Tracking Properties').Item('Part Number').Value=Path(new).stem
 return d
def replace_children(d,mapping):
 for fd in d.File.ReferencedFileDescriptors:
  name=Path(fd.FullFileName).name
  if name in mapping:fd.ReplaceReference(str(O/mapping[name]))
 health(d)
def shift(o,xyz):
 m=o.Transformation;v=m.Translation;v.X+=xyz[0]/10;v.Y+=xyz[1]/10;v.Z+=xyz[2]/10;m.SetTranslation(v,False);o.Transformation=m
def move_sketch(sk,dz,outer_delta=None,center=None,mixed=False):
 targets=[]
 for p in sk.SketchPoints:
  q=sk.SketchToModelSpace(p.Geometry);x,y,z=q.X*10,q.Y*10,q.Z*10
  outer=outer_delta is not None and (not mixed or abs(x)>25)
  delta=(outer_delta if z<center else 0) if outer else dz
  if delta:targets.append((p,sk.ModelToSketchSpace(tg.CreatePoint(x/10,y/10,(z+delta)/10))))
 sk.DeferUpdates=True
 try:
  for p,q in targets:p.MoveTo(q)
 finally:sk.DeferUpdates=False
def resize_panel(d,width,front,keep_extra=True):
 cd=d.ComponentDefinition;oldwidth=cd.Parameters.Item('panel_height').Value*10;delta=oldwidth-width;center=30-oldwidth/2
 if not keep_extra:
  for name in [f.Name for f in cd.Features][::-1]:
   if name.startswith('Added'):
    if name in [f.Name for f in cd.Features]:cd.Features.Item(name).Delete(False,False,False)
 cd.Parameters.Item('panel_height').Expression=f'{width} mm'
 outline=cd.Sketches.Item('Panel outline 74 x 60')
 outline.DeferUpdates=False;outline.Solve()
 points=[outline.SketchToModelSpace(p.Geometry) for p in outline.SketchPoints]
 correction=30-max(p.Z*10 for p in points)
 if abs(correction)>1e-6:
  a=outline.ModelToSketchSpace(tg.CreatePoint(0,0,0));b=outline.ModelToSketchSpace(tg.CreatePoint(0,0,correction/10))
  outline.MoveSketchObjects(col(list(outline.SketchLines)),tg.CreateVector2d(b.X-a.X,b.Y-a.Y),False,True)
 if front:
  for sk in cd.Sketches:
   if sk.Name in ['Face inside the original retaining lip profile','OLED viewing aperture profile']:move_sketch(sk,delta/2,delta,center,True)
   elif sk.Name in ['Flat face and retainer bearing land profile','Straight panel perimeter profile']:move_sketch(sk,0,delta,center)
   elif sk.Name.startswith(('Original 30 mm OLED','Switch body clearances','Finger key wells','LED sight holes','Rear M2 board pilots','J2 pin tail pocket','Straight through key openings','Bezel capture seat')):move_sketch(sk,delta/2)
 if keep_extra:
  # The added ear planes and clearance station were generated independently
  # of the original source ears. Move only those added stations.
  for p in cd.Parameters:
   if abs(p.Value-(-(oldwidth-40)-3.7)/10)<1e-7:p.Expression=f'{-(width-40)-3.7} mm'
  f=cd.Features.Item('Added layer M3 panel screw clearance');sk=f.Definition.Profile.Parent;c=sk.SketchCircles.Item(1);p=sk.SketchToModelSpace(c.CenterSketchPoint.Geometry);p.Z+=delta/10;c.CenterSketchPoint.MoveTo(sk.ModelToSketchSpace(p))
 for sketch in cd.Sketches:
  if sketch.HealthStatus==11779:sketch.DeferUpdates=False;sketch.Solve()
 health(d)
 return delta/2
def move_controls(module,dz):
 cd=module.ComponentDefinition
 targets={o.Name:o.Transformation.Cell(3,4)+dz/10 for o in cd.Occurrences if o.Name.startswith(('Finger key','LK-front-panel-revA','Mounted OLED'))}
 groups=[('LK-front-panel-revA:1','LK-front-panel-revA:1'),('Mounted OLED and header','OLED mount to carrier')]+[(f'Finger key {i}',f'Finger key {i}') for i in [1,2,3]]
 for name,prefix in groups:
  o=cd.Occurrences.ItemByName(name);target=targets[name]
  if abs(o.Transformation.Cell(3,4)-target)<1e-7:continue
  found=False
  for c in [c for c in cd.Constraints if c.Name.startswith(prefix)]:
   try:p=c.Offset;expr=p.Expression;v=p.Value
   except Exception:continue
   z=o.Transformation.Cell(3,4);p.Value=v+.1;assert module.Update2(False);response=o.Transformation.Cell(3,4)-z;p.Expression=expr;assert module.Update2(False)
   if abs(response)>.05:
    p.Value=v+(target-o.Transformation.Cell(3,4))*.1/response;assert module.Update2(False);found=True;break
  assert found and abs(o.Transformation.Cell(3,4)-target)<1e-6,(name,target,o.Transformation.Cell(3,4))
 health(module)
def xt60_cut(d,center):
 cd=d.ComponentDefinition
 for name in ['TempController XT60 seat, polarized corners and screw seats','Finished XT60 negative from tc-back-panel-150W']:
  if name in [f.Name for f in cd.Features]:cd.Features.Item(name).Delete(False,False,False)
 donor=doc(R/'ElectronicsBox/TempController-v2/tc-back-panel-150W.ipt');sk=donor.ComponentDefinition.Features.Item('XT60').Definition.Profile.Parent
 lines=[l for l in sk.SketchLines if not l.Construction][:4];pts=[sk.SketchToModelSpace(p.Geometry) for l in lines for p in [l.StartSketchPoint,l.EndSketchPoint]]
 cx=(min(p.X for p in pts)+max(p.X for p in pts))/2;cy=(min(p.Y for p in pts)+max(p.Y for p in pts))/2
 box=tg.CreateBox();box.MinPoint=tg.CreatePoint(cx-.63,cy-1.5,.3);box.MaxPoint=tg.CreatePoint(cx+.63,cy+1.5,.6)
 body=app.TransientBRep.CreateSolidBlock(box);app.TransientBRep.DoBoolean(body,app.TransientBRep.Copy(donor.ComponentDefinition.SurfaceBodies.Item(1)),C.kBooleanTypeDifference)
 m=tg.CreateMatrix();m.SetCoordinateSystem(tg.CreatePoint(-cy,-.3,-center/10-cx),tg.CreateVector(0,0,1),tg.CreateVector(1,0,0),tg.CreateVector(0,1,0));app.TransientBRep.Transform(body,m)
 base=cd.SurfaceBodies.Item(1);de=cd.Features.NonParametricBaseFeatures.CreateDefinition();de.BRepEntities=col([body]);de.OutputType=C.kSolidOutputType;de.IsAssociative=False
 f=cd.Features.NonParametricBaseFeatures.AddByDefinition(de);f.Name='Finished XT60 negative from tc-back-panel-150W'
 f=cd.Features.CombineFeatures.Add(base,col(list(f.SurfaceBodies)),C.kCutOperation,False);f.Name='TempController XT60 seat, polarized corners and screw seats';health(d)
def rod_length(d,length):
 cd=d.ComponentDefinition;f=cd.Features.ExtrudeFeatures.Item(1);p=f.Definition.Extent.Distance;p.Name='rod_length';p.Expression=f'{length} mm'
 p=f.Definition.Profile.Parent.PlanarEntity.Definition.Offset;p.Name='rod_start';p.Expression='60 mm - rod_length';f.Name='M3 threaded rod cut length'
 health(d);b=cd.SurfaceBodies.Item(1).PreciseRangeBox;assert abs(b.MinPoint.Z*10-(60-length))<1e-6 and abs(b.MaxPoint.Z*10-60)<1e-6
def resize_tie(d,rodfile,length):
 cd=d.ComponentDefinition
 for o in cd.Occurrences:
  path=Path(o.Definition.Document.FullFileName).name
  if path.startswith('LK-') and 'rod' in path.lower():o.Replace(str(O/rodfile),False);o.Name='M3 threaded rod'
  elif path=='M3-nut.ipt' and o.Transformation.Cell(3,4)<0:
   m=o.Transformation;v=m.Translation;v.Z=(60-length+.5)/10;m.SetTranslation(v,False);o.Transformation=m
 health(d)
def cleanup(initial):
 for suffix in ['.iam','.ipt']:
  paths=[]
  for d in list(app.Documents):
   try:
    if d.FullFileName not in initial and d.Views.Count==0 and not d.Dirty and d.FullFileName.endswith(suffix):paths.append(d.FullFileName)
   except Exception:pass
  for p in paths:
   try:
    d=next((d for d in app.Documents if d.FullFileName==p),None)
    if d is not None:d.ReleaseReference();d.Close(True)
   except Exception:pass
 print('ACQUIRED REMAINING',[(Path(d.FullFileName).relative_to(R).as_posix(),bool(d.Dirty),d.Views.Count) for d in app.Documents if d.FullFileName not in initial],flush=True)
