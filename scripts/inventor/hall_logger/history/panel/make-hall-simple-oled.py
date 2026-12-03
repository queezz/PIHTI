from hall_panel_ops import *
initial={d.FullFileName for d in app.Documents};old=app.SilentOperation;app.SilentOperation=True
protected=O/'LK-Hall-inward-sleeve.ipt';sleeve_sha=sha(protected)
try:
 original=doc(O/'LK-Hall-inward-front-panel.ipt');source=original.ComponentDefinition.SurfaceBodies.Item(1);original_bounds=bounds(source);body=app.TransientBRep.Copy(source)
 box=tg.CreateBox();box.MinPoint=tg.CreatePoint(-2.9,0,-2.85);box.MaxPoint=tg.CreatePoint(2.9,.635,2.35);fill=app.TransientBRep.CreateSolidBlock(box);app.TransientBRep.DoBoolean(body,fill,C.kBooleanTypeUnion)
 d=app.Documents.Add(C.kPartDocumentObject,str(R/'PIHTI Templates/Standard.ipt'),False);base_solid(d,body,'Original printed sleeve interface with continuous blank face');cd=d.ComponentDefinition
 try:d.ActiveMaterial=original.ActiveMaterial.CopyTo(d)
 except Exception:pass
 params(cd,{'oled_mount_opening_width':'30 mm','oled_mount_entry_chamfer':'0.5 mm','oled_flange_clearance_width':'36.4 mm','oled_flange_recess_depth':'3.35 mm'})
 s=sketch(cd,plane(cd,6.35,'Unchanged printed sleeve front face'),'Centered original OLED mount aperture');rounded(s,0,-2.5,30,30,2);extrude(cd,s,'Original 30 mm OLED friction seat','6.35 mm',True,True)
 s=sketch(cd,plane(cd,0,'OLED flange inside face'),'Clearance for original square OLED mount flange');rectangle(s,0,-2.5,36.4,36.4);extrude(cd,s,'Original OLED mount rear flange pocket','oled_flange_recess_depth',False,True)
 edges=[]
 for e in cd.SurfaceBodies.Item(1).Edges:
  b=e.Evaluator.RangeBox
  if abs(b.MinPoint.Y-.635)<1e-7 and abs(b.MaxPoint.Y-.635)<1e-7 and b.MinPoint.X>=-1.501 and b.MaxPoint.X<=1.501 and b.MinPoint.Z>=-1.751 and b.MaxPoint.Z<=1.251:edges.append(e)
 assert len(edges)==8,len(edges)
 f=cd.Features.ChamferFeatures.AddUsingDistance(col(edges,'Edge'),'oled_mount_entry_chamfer');f.Name='Proven OLED seat entry chamfer'
 for s in cd.Sketches:s.Visible=False;s.Solve()
 health(d);assert cd.SurfaceBodies.Count==1;assert np.max(abs(bounds(cd.SurfaceBodies.Item(1))-original_bounds))<1e-6
 target=O/'LK-Hall-simple-oled-front-panel.ipt';assert not target.exists();d.PropertySets.Item('Design Tracking Properties').Item('Part Number').Value=target.stem;d.SaveAs(str(target),False)
 # Keep the exact origin definitions used by the selected top assembly.
 a=copy_native(O/'Hall-inward-display-module.iam','Hall-simple-oled-display-module.iam');ac=a.ComponentDefinition
 screwposes=[array(o.Transformation) for o in ac.Occurrences if Path(o.Definition.Document.FullFileName).name=='M3x8-BHCS.ipt'];assert len(screwposes)==4
 for c in list(ac.Constraints):c.Delete()
 for o in list(ac.Occurrences):o.Delete()
 o=ac.Occurrences.Add(d.FullFileName,tg.CreateMatrix());o.Name='Simple OLED removable front panel';o.Grounded=True
 for i,m in enumerate(screwposes,1):
  o=ac.Occurrences.Add(str(R/'ContentCenter/Fastners/M3x8-BHCS.ipt'),matrix(m));o.Name=f'Front panel M3 screw {i}';o.Grounded=True
 placements=json.loads((S/'oled-xt60-datums.json').read_text())['simple_front_occurrences'];delta=np.array([.5891061812211791,-4.665,-.25])
 for item in placements:
  if item['name']=='sensor-box-front-panel':continue
  m=np.array(item['matrix_cm']);m[:3,3]+=delta;o=ac.Occurrences.Add(str(R/item['file']),matrix(m));o.Name=item['name'];o.Grounded=True
  try:o.ActiveModelState=item['state']
  except Exception:pass
 health(a);save_only(a)
 top=copy_native(O/'Hall-current-inward-trial.iam','Hall-current-simple-oled.iam');display=next(o for o in top.ComponentDefinition.Occurrences if Path(o.Definition.Document.FullFileName).name=='Hall-inward-display-module.iam');display.Replace(a.FullFileName,False);display.Name='Simple OLED front option';health(top);save_only(top)
 assert sha(protected)==sleeve_sha
 report={'assembly':'Hall-current-simple-oled.iam','front_module':'Hall-simple-oled-display-module.iam','front_panel':target.name,'original_mount':'ElectronicsBox/esp32-ambient-logger/oled-screen-mount.ipt','source_placement_assembly':'ElectronicsBox/modular-sensor-box/SensorBox-panel-fit.iam','placement_translation_mm':(delta*10).tolist(),'aperture_mm':[30,30],'aperture_corner_radius_mm':2,'aperture_center_panel_xz_mm':[0,-2.5],'rear_flange_clearance_mm':[36.4,36.4],'rear_flange_pocket_depth_mm':3.35,'entry_chamfer_mm':.5,'mount_and_OLED_unmodified':True,'current_PCB_front_preserved':'Hall-current-inward-trial.iam','panel_bounds_mm':bounds(cd.SurfaceBodies.Item(1)).tolist(),'printed_sleeve_sha256_unchanged':sleeve_sha,'native_health':'pass'}
 (O/'hall-simple-oled-check.json').write_text(json.dumps(report,indent=2)+'\n');print('SAVED SIMPLE OLED VARIANT',flush=True)
finally:
 app.SilentOperation=old;cleanup(initial)
