import sys,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent.parent/'panel-scratch'))
from hall_panel_ops import *
S=Path(__file__).parent;app.SilentOperation=True;tx=None;protected=sha(O/'LK-Hall-inward-sleeve.ipt')
try:
 d=doc(O/'LK-Hall-inward-rear-panel.ipt');a=doc(O/'Hall-inward-rear-module.iam');d.SaveAs(str(S/'before-compact-nut-rear.ipt'),True);a.SaveAs(str(S/'before-compact-nut-module.iam'),True);cd=d.ComponentDefinition;before=bounds(cd.SurfaceBodies.Item(1));tx=app.TransactionManager.StartTransaction(d,'Compact slide in M3 nut holders')
 f=cd.Features.Item('Rear loaded heat insert sockets');sname=f.Definition.Profile.Parent.Name;f.Delete(False,False,False);s=next((s for s in cd.Sketches if s.Name==sname),None)
 if s is not None and not s.Consumed:s.Delete()
 p=cd.WorkPlanes.Item('XT60 insert installation face');p.Delete()
 for name in ['xt60_insert_pilot_diameter','xt60_insert_pilot_depth']:cd.Parameters.UserParameters.Item(name).Delete()
 p=cd.Parameters.UserParameters.Item('xt60_insert_post_depth');p.Name='xt60_nut_holder_depth';p.Expression='4 mm'
 cd.Features.Item('XT60 insert posts').Name='Compact XT60 nut holders';cd.Features.Item('Compact XT60 nut holders').Definition.Profile.Parent.Name='Rounded compact nut holder sections';cd.Features.Item('Tapered XT60 post roots').Name='Supported nut holder roots';cd.Features.Item('XT60 body and installation clearance').Definition.Extent.Distance.Expression='xt60_nut_holder_depth'
 params(cd,{'xt60_nut_pocket_flats':'5.8 mm','xt60_nut_pocket_depth':'2.6 mm','xt60_nut_front_land':'0.6 mm','xt60_nut_rear_roof':'0.8 mm'})
 pocket=plane(cd,-.6,'M3 nut front bearing face');s=sketch(cd,pocket,'Two actual M3 hex nut pockets');radius=5.8/math.sqrt(3)
 for cx in [-12.5,12.5]:
  pts=[tg.CreatePoint2d((cx+radius*math.cos(math.radians(t)))/10,(-19.5+radius*math.sin(math.radians(t)))/10) for t in [30,90,150,210,270,330]];vs=[s.SketchPoints.Add(p,False) for p in pts];es=[s.SketchLines.AddByTwoPoints(vs[i],vs[(i+1)%6]) for i in range(6)];fixed(s,es)
 extrude(cd,s,'Captured M3 nut seats','xt60_nut_pocket_depth',True,True)
 s=sketch(cd,pocket,'Side loading slots for the M3 nuts')
 for cx,sign in [(-12.5,-1),(12.5,1)]:rectangle(s,cx+sign*3.6,-19.5,7.2,2*radius)
 extrude(cd,s,'Slide nuts in from the outside edges','xt60_nut_pocket_depth',True,True)
 # Remove the unprintably thin inner ligament beside the connector; the
 # angled hex ends retain the nut and the rear roof captures it axially.
 s=sketch(cd,pocket,'Open inner relief at the XT60 body')
 for cx,sign in [(-12.5,1),(12.5,-1)]:rectangle(s,cx+sign*3.7,-19.5,1.8,4)
 extrude(cd,s,'Open inner sides of compact nut holders','xt60_nut_pocket_depth',True,True)
 health(d);assert np.max(abs(bounds(cd.SurfaceBodies.Item(1))-before))<1e-5;assert all(s.Consumed and not s.Visible for s in cd.Sketches);tx.End();tx=None;save_only(d)
 ac=a.ComponentDefinition
 for o in list(ac.Occurrences):
  if 'heat insert' in o.Name:o.Delete()
  elif o.Name.startswith('XT60 M3 x 20'):
   o.Replace(str(R/'ContentCenter/Fastners/M3x10-BHCS.ipt'),False);o.Name=o.Name.replace('x 20','x 10')
 for x in [-12.5,12.5]:
  o=ac.Occurrences.Add(str(R/'ContentCenter/Fastners/M3-nut.ipt'),matrix([[0,0,1,x/10],[-1,0,0,-.06],[0,-1,0,-1.95],[0,0,0,1]]));o.Name=f'Captured XT60 M3 nut {x}';o.Grounded=True
 health(a);save_only(a)
 # Keep the button faces above the now taller OLED bezel for normal finger use.
 cap=copy_native(O/'LK-Hall-captive-key.ipt','LK-Hall-socketed-captive-key.ipt');cap.ComponentDefinition.Features.Item('Finger pad').Definition.Extent.Distance.Expression='12.34 mm';save_only(cap)
 display=doc(O/'Hall-inward-display-module.iam')
 for o in display.ComponentDefinition.Occurrences:
  if o.Name.startswith('Finger key'):o.Replace(cap.FullFileName,False)
 save_only(display)
 for name in ['Hall-current-inward-trial.iam','Hall-current-simple-oled.iam']:save_only(doc(O/name))
 assert sha(O/'LK-Hall-inward-sleeve.ipt')==protected
 report={'panel':'LK-Hall-inward-rear-panel.ipt','module':'Hall-inward-rear-module.iam','holder_projection_inside_mm':4,'old_insert_post_projection_mm':16,'nut':'ContentCenter/Fastners/M3-nut.ipt','nut_across_flats_mm':5.5,'nut_thickness_mm':2.4,'pocket_across_flats_mm':5.8,'pocket_depth_mm':2.6,'front_nut_land_mm':.6,'rear_retaining_roof_mm':.8,'nut_loading':'Slide in from the two outside edges; hex walls stop rotation and the roof retains the nut axially. Start both flange screws before closing the box.','screws':'2 x M3 x 10 button head','thread_engagement_mm':2.4,'screw_tip_projection_past_nut_mm':1.9,'insert_occurrences_remaining':0,'printed_sleeve_sha256_unchanged':protected,'note':'The inside aperture relief is deliberately open beside the nut; it avoids a thin printed ligament against the XT60 body.'};(O/'hall-xt60-nut-trap-check.json').write_text(json.dumps(report,indent=2)+'\n')
 report={'part':'LK-Hall-socketed-captive-key.ipt','quantity':3,'finger_pad_length_mm':12.34,'total_height_mm':14.14,'face_y_mm':15.94,'bezel_front_y_mm':15.14,'proud_above_bezel_mm':.8,'guide_and_capture_geometry_unchanged':True,'source_short_cap_preserved':'LK-Hall-captive-key.ipt'};(O/'hall-socketed-cap-check.json').write_text(json.dumps(report,indent=2)+'\n');print('COMPACT NUT TRAPS AND ACCESSIBLE CAPS SAVED',flush=True)
finally:
 if tx is not None:tx.Abort()
 app.SilentOperation=False
 for ext in ['.iam','.ipt']:
  for path in [d.FullFileName for d in app.Documents if d.Views.Count==0 and d.FullFileName.endswith(ext)]:
   try:d=next(d for d in app.Documents if d.FullFileName==path);d.ReleaseReference();d.Close(True)
   except Exception:pass
