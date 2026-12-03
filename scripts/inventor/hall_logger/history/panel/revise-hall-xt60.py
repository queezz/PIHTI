from hall_panel_ops import *
initial={d.FullFileName:{'dirty':bool(d.Dirty),'views':d.Views.Count} for d in app.Documents};old=app.SilentOperation;app.SilentOperation=True;tx=None
protected=O/'LK-Hall-inward-sleeve.ipt';sleeve_sha=sha(protected)
try:
 assert Path(app.DesignProjectManager.ActiveDesignProject.FullFileName)==R/'PIHTI.ipj'
 d=doc(O/'LK-Hall-inward-rear-panel.ipt');a=doc(O/'Hall-inward-rear-module.iam');health(d);health(a);cd=d.ComponentDefinition;before=app.TransientBRep.Copy(cd.SurfaceBodies.Item(1));oldbounds=bounds(before)
 assert not any(f.Name=='XT60 insert posts' for f in cd.Features)
 shutil.copy2(d.FullFileName,S/'before-insert-rear-panel.ipt');shutil.copy2(a.FullFileName,S/'before-insert-rear-module.iam');d.SaveAs(str(S/'before-insert-live-rear-panel.ipt'),True)
 # Capture the actual finished body aperture and the connector's flange outline.
 aperture=None
 for f in before.Faces:
  box=f.Evaluator.RangeBox
  if f.SurfaceType!=C.kPlaneSurface or abs(box.MinPoint.Y)>1e-7 or abs(box.MaxPoint.Y)>1e-7:continue
  for loop in f.EdgeLoops:
   b=loopbox(loop)
   if abs(b[0,0]+9.45)<.01 and abs(b[1,0]-9.45)<.01 and abs((b[0,2]+b[1,2])/2+19.5)<.01:aperture=loop
 assert aperture is not None
 connector=next(o for o in a.ComponentDefinition.Occurrences if o.Name=='XT60 current input');case=next(o for o in connector.Definition.Occurrences if 'Case^' in Path(o.Definition.Document.FullFileName).name);body=case.Definition.SurfaceBodies.Item(1)
 face=next(f for f in body.Faces if f.SurfaceType==C.kPlaneSurface and abs(f.Evaluator.RangeBox.MinPoint.Z+.31)<1e-7 and abs(f.Evaluator.RangeBox.MaxPoint.Z+.31)<1e-7 and f.Evaluator.Area>2)
 source_transform=connector.Transformation;source_transform.PostMultiplyBy(case.Transformation)
 tx=app.TransactionManager.StartTransaction(d,'XT60 shaped seat and captive M3 inserts')
 params(cd,{'xt60_seat_depth':'1 mm','xt60_insert_post_depth':'16 mm','xt60_insert_pilot_diameter':'4.6 mm','xt60_insert_pilot_depth':'5.2 mm','xt60_screw_clearance':'3.3 mm'})
 p0=plane(cd,0,'XT60 inside panel datum');p3=plane(cd,3,'XT60 outside flange datum');back=plane(cd,-16,'XT60 insert installation face')
 seat=pocket_profile(cd,p3,face,source_transform,'XT60 actual flange contour with 0.15 mm clearance');extrude(cd,seat,'Recessed XT60 flange seat','xt60_seat_depth',True,True)
 s=sketch(cd,p0,'Rounded square XT60 insert post sections')
 for x in [-12.5,12.5]:rounded(s,x,-19.5,9,9,1.5)
 extrude(cd,s,'XT60 insert posts','xt60_insert_post_depth')
 s=sketch(cd,p0,'Supported XT60 insert post roots')
 for x in [-12.5,12.5]:rounded(s,x,-19.5,13,13,3.5)
 extrude(cd,s,'Tapered XT60 post roots','2 mm',taper='-45 deg')
 s=sketch(cd,p0,'Preserved XT60 body aperture continued through posts');es=contour(s,aperture);fixed(s,es);extrude(cd,s,'XT60 body and installation clearance','10.8 mm',True,True)
 s=sketch(cd,p0,'XT60 axial M3 screw passages');circles(s,[(-12.5,-19.5),(12.5,-19.5)],'xt60_screw_clearance',cd);extrude(cd,s,'Clear M3 passages to rear inserts','xt60_insert_post_depth',True,True)
 s=sketch(cd,back,'M3 x 5 heat insert receiving bores');circles(s,[(-12.5,-19.5),(12.5,-19.5)],'xt60_insert_pilot_diameter',cd);extrude(cd,s,'Rear loaded heat insert sockets','xt60_insert_pilot_depth',False,True)
 health(d);assert np.max(abs(bounds(cd.SurfaceBodies.Item(1))-oldbounds))<1e-6;assert all(s.Consumed and not s.Visible for s in cd.Sketches);tx.End();tx=None
 # Move the original connector into its new one millimetre flange seat.
 m=connector.Transformation;v=m.Translation;v.Y-=.1;m.SetTranslation(v,False);connector.Transformation=m
 removed=[]
 for o in list(a.ComponentDefinition.Occurrences):
  if o.Name.startswith('XT60 M3 nut'):removed.append(o.Name);o.Delete()
  elif o.Name.startswith('XT60 M3 x 10 flange screw'):
   o.Replace(str(R/'ContentCenter/Fastners/M3x20-BHCS.ipt'),False);o.Name=o.Name.replace('x 10','x 20');m=o.Transformation;v=m.Translation;v.Y-=.1;m.SetTranslation(v,False);o.Transformation=m
 for x in [-12.5,12.5]:
  target=np.array([[1,0,0,x/10],[0,0,1,-1.6],[0,-1,0,-1.95],[0,0,0,1]]);o=a.ComponentDefinition.Occurrences.Add(str(R/'ContentCenter/Fastners/brass-insert-m3x5.ipt'),matrix(target));o.Name=f'XT60 M3 x 5 heat insert {x}';o.Grounded=True
 health(a);save_only(d);save_only(a);assert sha(protected)==sleeve_sha
 report={'panel':'LK-Hall-inward-rear-panel.ipt','module':'Hall-inward-rear-module.iam','seat_recess_mm':1,'seat_side_clearance_mm':.2,'insert':'ContentCenter/Fastners/brass-insert-m3x5.ipt','insert_outer_diameter_mm':5,'insert_length_mm':5,'receiving_pilot_diameter_mm':4.6,'receiving_depth_mm':5.2,'post_section_mm':[9,9],'post_corner_radius_mm':1.5,'post_depth_mm':16,'body_relief_depth_mm':10.8,'insert_to_connector_plastic_axial_gap_mm':.5,'screws':'2 x M3 x 20 button head','thread_engagement_mm':3.9,'removed_loose_nuts':removed,'original_panel_bounds_mm':oldbounds.tolist(),'revised_panel_bounds_mm':bounds(cd.SurfaceBodies.Item(1)).tolist(),'printed_sleeve_sha256_unchanged':sleeve_sha,'native_health':'pass'}
 (O/'hall-xt60-insert-check.json').write_text(json.dumps(report,indent=2)+'\n');print('SAVED REAR INSERT REVISION',flush=True)
finally:
 if tx is not None:tx.Abort()
 app.SilentOperation=old;cleanup(set(initial))
