import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent.parent/'panel-scratch'))
from hall_panel_ops import *
S=Path(__file__).parent;app.SilentOperation=True
try:
 src=Path('C:/Program Files/KiCad/9.0/share/kicad/3dmodels/Connector_PinHeader_2.54mm.3dshapes/PinHeader_1x04_P2.54mm_Vertical.step');staged=S/src.name;shutil.copy2(src,staged)
 from OCP.STEPControl import STEPControl_Reader
 from OCP.BRepCheck import BRepCheck_Analyzer
 rd=STEPControl_Reader();assert int(rd.ReadFile(str(staged)))==1;rd.TransferRoots();assert BRepCheck_Analyzer(rd.OneShape()).IsValid()
 target=O/'OLED-PinHeader-1x04-P254.step';shutil.copy2(staged,target);d=app.Documents.Add(C.kPartDocumentObject,str(R/'PIHTI Templates/Standard.ipt'),False);cd=d.ComponentDefinition;de=cd.ReferenceComponents.ImportedComponents.CreateDefinition(str(target));de.ReferenceModel=True;de.ImportedAssemblyOrganizationType=C.kImportedAsMultibodyPart;cd.ReferenceComponents.ImportedComponents.Add(de);health(d);print('STOCK MALE',[(b.Name,bounds(b).tolist()) for b in cd.SurfaceBodies],flush=True)
 p=cd.WorkPlanes.AddFixed(tg.CreatePoint(0,0,-.163),tg.CreateUnitVector(1,0,0),tg.CreateUnitVector(0,1,0));p.Name='OLED solder tail trim plane';p.Visible=False;s=sketch(cd,p,'Clip only the OLED solder tails');rectangle(s,0,-3.81,6,15);extrude(cd,s,'Solder tails retain original installed length','5 mm',False,True);health(d);d.SaveAs(str(O/'LK-Hall-OLED-male-header.ipt'),False)
 # This copy retains all optical/PCB detail but has a separate standard male strip.
 d=copy_native(O/'LK-Hall-OLED-096-reference.ipt','LK-Hall-OLED-096-headerless.ipt');d.ComponentDefinition.Features.Item('Body3').Delete(False,False,False);save_only(d)
 a=doc(O/'Hall-socketed-OLED-mount.iam');ac=a.ComponentDefinition
 # Origins remain in the existing mounted module's coordinate system.
 moved=[o for o in ac.Occurrences if 'OLED-096' in o.Definition.Document.FullFileName or o.Name.startswith('M1.6 socket screw')]
 for o in moved:
  target=array(o.Transformation);target[1,3]+=.0254
  for c in list(ac.Constraints):
   if c.Name.startswith(o.Name+' datum'):c.Delete()
  o.Grounded=True
  if 'OLED-096' in o.Definition.Document.FullFileName:o.Replace(str(O/'LK-Hall-OLED-096-headerless.ipt'),False)
  o.Transformation=matrix(target)
  # Existing axis-aligned origin recipe, without re-running the asset builder.
  scope={};exec((S/'build-socketed-oled-stack.py').read_text().split('try:\n')[0],scope);scope['locate'](a,o,target)
 male=ac.Occurrences.Add(str(O/'LK-Hall-OLED-male-header.ipt'),matrix([[1,0,0,-1.747],[0,0,-1,1.0955],[0,1,0,.381],[0,0,0,1]]));male.Name='OLED standard male header with full mating pins';scope['locate'](a,male,array(male.Transformation))
 for name,length in [('LK-Hall-OLED-socket-standoff.ipt',11.04),('LK-Hall-OLED-socket-standoff-lower.ipt',11.02)]:
  p=doc(O/name);p.ComponentDefinition.Parameters.Item('StandoffHeight').Expression=f'{length} mm';save_only(p)
 save_only(a)
 d=doc(O/'LK-Hall-socketed-OLED-bezel.ipt');cd=d.ComponentDefinition;cd.Parameters.Item('bezel_front').Expression='15.14 mm';cd.Parameters.Item('bezel_depth').Expression='8.79 mm';cd.WorkPlanes.Item('OLED bezel front face').SetFixed(tg.CreatePoint(0,1.514,0),tg.CreateUnitVector(1,0,0),tg.CreateUnitVector(0,0,1));cd.Features.Item('OLED board and screw head cavity').Definition.Extent.Distance.Expression='7.59 mm';save_only(d)
 for name in ['Hall-inward-display-module.iam','Hall-current-inward-trial.iam']:save_only(doc(O/name))
 p=O/'hall-female-socket-stack-check.json';r=json.loads(p.read_text());r.update({'male_header':'LK-Hall-OLED-male-header.ipt','male_insulator_height_mm':2.54,'OLED_raise_from_old_stack_mm':8.5,'laminate_to_laminate_gap_mm':11.04,'upper_support_mm':11.04,'lower_support_mm':11.02,'male_socket_pin_engagement_mm':6,'separate_original_header_removed_from_OLED_copy':True});r.pop('OLED_male_insulator_height_mm',None);r.pop('support_to_OLED_face_gap_mm',None);p.write_text(json.dumps(r,indent=2)+'\n')
 p=O/'hall-socketed-bezel-check.json';r=json.loads(p.read_text());r.update({'bezel_front_plane_mm':15.14,'bezel_depth_mm':8.79});p.write_text(json.dumps(r,indent=2)+'\n');print('STANDARD MATING HEADER STACK SAVED',flush=True)
finally:
 app.SilentOperation=False
 for ext in ['.iam','.ipt']:
  for path in [d.FullFileName for d in app.Documents if d.Views.Count==0 and d.FullFileName.endswith(ext)]:
   try:d=next(d for d in app.Documents if d.FullFileName==path);d.ReleaseReference();d.Close(True)
   except Exception:pass
 for d in list(app.Documents):
  if not d.FullFileName and d.Views.Count==0:d.Close(True)
