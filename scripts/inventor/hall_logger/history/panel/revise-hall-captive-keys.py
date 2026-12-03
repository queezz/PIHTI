from hall_panel_ops import *
initial={d.FullFileName for d in app.Documents};old=app.SilentOperation;app.SilentOperation=True;tx=None
source=O/'LK-TC-logger-display-key.ipt';source_sha=sha(source);sleeve_sha=sha(O/'LK-Hall-inward-sleeve.ipt')
try:
 p=doc(O/'LK-Hall-inward-front-panel.ipt');a=doc(O/'Hall-inward-display-module.iam');oldbounds=bounds(p.ComponentDefinition.SurfaceBodies.Item(1));p.SaveAs(str(S/'before-captive-front-panel.ipt'),True);a.SaveAs(str(S/'before-captive-display-module.iam'),True)
 target=O/'LK-Hall-captive-key.ipt'
 if target.exists():
  prior=next((d for d in app.Documents if d.FullFileName==str(target)),None)
  if prior is not None:prior.Close(True)
  assert not any(o.Name.startswith('Finger key') and o.Definition.Document.FullFileName==str(target) for o in a.ComponentDefinition.Occurrences)
  target.unlink()
 d=copy_native(source,'LK-Hall-captive-key.ipt');cd=d.ComponentDefinition
 cd.Sketches.Item('Finger pad profile').SketchCircles.Item(1).Radius=.62;cd.Features.Item('Finger pad').Definition.Extent.Distance.Expression='3.55 mm'
 params(cd,{'key_skirt_diameter':'12.4 mm','key_skirt_clearance':'9.2 mm','key_flange_diameter':'14.6 mm','key_skirt_length':'1.8 mm','key_flange_thickness':'1 mm'})
 s=sketch(cd,plane(cd,0,'Switch contact datum'),'Hollow skirt around switch body');circles(s,[(0,0)],'key_skirt_diameter',cd);circles(s,[(0,0)],'key_skirt_clearance',cd);extrude(cd,s,'Supported hollow switch skirt','key_skirt_length')
 s=sketch(cd,plane(cd,-.8,'Captive flange top datum'),'Captive rear flange annulus');circles(s,[(0,0)],'key_flange_diameter',cd);circles(s,[(0,0)],'key_skirt_clearance',cd);extrude(cd,s,'Positive retaining flange','key_flange_thickness')
 for s in cd.Sketches:s.Solve();s.Visible=False
 health(d);assert cd.SurfaceBodies.Count==1;assert all(s.Consumed and not s.Visible for s in cd.Sketches);save_only(d)
 tx=app.TransactionManager.StartTransaction(p,'Rear counterbores capture Hall keys');pc=p.ComponentDefinition;params(pc,{'key_retaining_pocket_diameter':'15 mm','key_retaining_shoulder_depth':'3 mm'});s=sketch(pc,plane(pc,0,'Key pocket inside datum'),'Three key retaining pockets');circles(s,[(18.5,z) for z in [13.6,-2.4,-18.4]],'key_retaining_pocket_diameter',pc);extrude(pc,s,'Rear captive key counterbores','key_retaining_shoulder_depth',False,True);health(p);assert np.max(abs(bounds(pc.SurfaceBodies.Item(1))-oldbounds))<1e-6;tx.End();tx=None
 keys=[o for o in a.ComponentDefinition.Occurrences if o.Name.startswith('Finger key')];assert len(keys)==3
 for o in keys:o.Replace(d.FullFileName,False)
 health(a);save_only(p);save_only(a);assert sha(source)==source_sha;assert sha(O/'LK-Hall-inward-sleeve.ipt')==sleeve_sha
 report={'key':'LK-Hall-captive-key.ipt','quantity':3,'cap_guide_diameter_mm':12.4,'panel_guide_diameter_mm':12.9,'rear_flange_diameter_mm':14.6,'flange_thickness_mm':1,'rear_pocket_diameter_mm':15,'pocket_depth_mm':3,'hollow_skirt_inner_diameter_mm':9.2,'cap_proud_of_panel_mm':.8,'rest_flange_to_shoulder_gap_mm':.2,'radial_retention_overlap_mm':.85,'retention':'Rear flange stops against panel shoulder; PCB closes the inside','shared_original_key_sha256_unchanged':source_sha,'printed_sleeve_sha256_unchanged':sleeve_sha,'panel_bounds_before_mm':oldbounds.tolist(),'panel_bounds_after_mm':bounds(pc.SurfaceBodies.Item(1)).tolist(),'native_health':'pass'}
 (O/'hall-captive-key-check.json').write_text(json.dumps(report,indent=2)+'\n');print('SAVED CAPTIVE BUTTONS',flush=True)
finally:
 if tx is not None:tx.Abort()
 app.SilentOperation=old;cleanup(initial)
