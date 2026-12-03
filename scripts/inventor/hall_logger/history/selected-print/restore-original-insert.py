import sys,json,numpy as np
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent.parent/'panel-scratch'))
from hall_panel_ops import *
S=Path(__file__).parent;initial={d.FullFileName for d in app.Documents};old=app.SilentOperation;app.SilentOperation=True
report={'selection':'Original owner OLED insert front and TempController XT60 fasteners','assemblies':[]}
pre=json.loads((S/'preflight.json').read_text())
try:
 assert Path(app.DesignProjectManager.ActiveDesignProject.FullFileName)==R/'PIHTI.ipj'
 assert not any(d.FullFileName in initial and (d.Dirty or d.Views.Count) for d in app.Documents if Path(d.FullFileName).name in ['Hall-current-simple-oled.iam','Hall-inward-rear-module.iam'])
 # Copy the previous matching panel via Inventor; leave the newer direct-post
 # and socketed designs intact as alternatives.
 target=O/'LK-Hall-original-insert-front-panel.ipt'
 if target.exists():panel=doc(target)
 else:
  panel=doc(S/'pre-header/LK-Hall-simple-oled-front-panel.ipt');health(panel);panel.SaveAs(str(target),False)
 panel.PropertySets.Item('Design Tracking Properties').Item('Part Number').Value=target.stem;save_only(panel)
 oled=doc(O/'LK-Hall-original-insert-OLED.ipt') if (O/'LK-Hall-original-insert-OLED.ipt').exists() else copy_native(O/'LK-Hall-OLED-096-reference.ipt','LK-Hall-original-insert-OLED.ipt');cd=oled.ComponentDefinition
 f=next((f for f in cd.Features if f.Name=='Shorten the four exposed pins by 1.373 mm'),None)
 if f is not None:
  sname=f.Definition.Profile.Parent.Name;f.Delete(False,False,False);s=next((s for s in cd.Sketches if s.Name==sname),None)
  if s is not None and not s.Consumed:s.Delete()
 p=next((p for p in cd.WorkPlanes if p.Name=='Simple front male pin trim plane'),None)
 if p is not None:p.Delete()
 save_only(oled)
 target=O/'Hall-original-insert-display-module.iam'
 if target.exists():a=doc(target)
 else:a=doc(S/'pre-header/Hall-simple-oled-display-module.iam');a.SaveAs(str(target),False)
 for o in a.ComponentDefinition.Occurrences:
  name=Path(o.Definition.Document.FullFileName).name
  if name=='LK-Hall-simple-oled-front-panel.ipt':o.Replace(panel.FullFileName,False);o.Name='Original printed OLED insert front'
  elif name=='OLED-128x64-0.96.ipt':o.Replace(oled.FullFileName,False);o.Name='OLED with original full length pins'
 a.PropertySets.Item('Design Tracking Properties').Item('Part Number').Value=target.stem;save_only(a)
 top=doc(O/'Hall-current-simple-oled.iam')
 front=next(o for o in top.ComponentDefinition.Occurrences if Path(o.Definition.Document.FullFileName).name in ['Hall-simple-oled-display-module.iam','Hall-original-insert-display-module.iam']);front.Replace(a.FullFileName,False);front.Name='Original printed insert OLED front';save_only(top)
 # Transfer the exact screws relative to the identical connector in the
 # owner's print-tested TempController, including its countersunk seating.
 donor=doc(R/'ElectronicsBox/TempController-v2/TempController-v2.iam')
 connector=next(o for o in donor.ComponentDefinition.Occurrences if Path(o.Definition.Document.FullFileName).name=='Amass_XT60E-F.iam')
 ds=[o for o in donor.ComponentDefinition.Occurrences if o.Name in ['UNI 5933 M3 x 8:1','UNI 5933 M3 x 8:4']];assert len(ds)==2
 relative=[np.linalg.inv(array(connector.Transformation))@array(o.Transformation) for o in ds]
 rear=doc(O/'Hall-inward-rear-module.iam');rc=next(o for o in rear.ComponentDefinition.Occurrences if Path(o.Definition.Document.FullFileName).name=='Amass_XT60E-F.iam')
 screws=[o for o in rear.ComponentDefinition.Occurrences if o.Name.startswith('XT60 M3 x 10')];assert len(screws)==2
 for o,pose in zip(sorted(screws,key=lambda o:array(o.Transformation)[0,3]),sorted(relative,key=lambda m:(array(rc.Transformation)@m)[0,3])):
  o.Replace(str(R/'ContentCenter/Fastners/M3x8-countersunk.ipt'),False);o.Grounded=True;o.Transformation=matrix(array(rc.Transformation)@pose);o.Name='XT60 M3 x 8 countersunk '+str(round(array(o.Transformation)[0,3]*10,3))
 save_only(rear)
 for name in ['Hall-current-simple-oled.iam','Hall-current-inward-trial.iam']:save_only(doc(O/name))
 report['XT60']={'reference_assembly':'ElectronicsBox/TempController-v2/TempController-v2.iam','reference_occurrences':[o.Name for o in ds],'screws':'ContentCenter/Fastners/M3x8-countersunk.ipt','nominal_overall_length_mm':8,'relative_to_connector_matrices_cm':[m.tolist() for m in relative],'nut_holder_projection_inside_mm':4,'nuts':'2 x M3; existing side-loading pockets','long_screws_and_inserts_used':False}
 report['front']={'panel':panel.FullFileName[len(str(R))+1:].replace('\\','/'),'module':a.FullFileName[len(str(R))+1:].replace('\\','/'),'original_part_geometry_restored_from_commit':'0616daa','original_mount':'ElectronicsBox/esp32-ambient-logger/oled-screen-mount.ipt','original_surround':'ElectronicsBox/modular-sensor-box/sensor-box-oled-sleeve-trial.ipt','original_M2_screws':'4 x M2 x 4 socket head','OLED_reference':'LK-Hall-original-insert-OLED.ipt','OLED_pin_trim_required':False}
 for p,h in pre['protected_sources'].items():assert sha(R/p)==h,p
 report['protected_sources_unchanged']=pre['protected_sources'];report['changed_native']=['LK-Hall-original-insert-front-panel.ipt','LK-Hall-original-insert-OLED.ipt','Hall-original-insert-display-module.iam','Hall-inward-rear-module.iam','Hall-current-simple-oled.iam','Hall-current-inward-trial.iam']
 (S/'selection-native.json').write_text(json.dumps(report,indent=2)+'\n');print('SELECTED ORIGINAL INSERT AND DONOR M3x8 COUNTERSUNK SCREWS',flush=True)
finally:
 for ext in ['.iam','.ipt']:
  for p in [d.FullFileName for d in app.Documents if d.FullFileName not in initial and d.Views.Count==0 and d.FullFileName.endswith(ext)]:
   try:d=next(d for d in app.Documents if d.FullFileName==p);d.ReleaseReference();d.Close(True)
   except Exception:pass
 app.SilentOperation=old
 print('REMAINING TASK BACKGROUND',[(d.FullFileName,bool(d.Dirty)) for d in app.Documents if d.FullFileName not in initial and d.Views.Count==0],flush=True)
