import sys,json,hashlib,subprocess
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).parent.parent/'panel-scratch'))
from hall_panel_ops import *
S=Path(__file__).parent
initial={d.FullFileName:{'dirty':bool(d.Dirty),'views':d.Views.Count} for d in app.Documents}
old=app.SilentOperation;app.SilentOperation=True
report={'initial_documents':initial,'active_project':app.DesignProjectManager.ActiveDesignProject.FullFileName,'affected':[]}
assert Path(report['active_project'])==R/'PIHTI.ipj'
try:
 for name in ['Hall-current-simple-oled.iam','Hall-simple-oled-display-module.iam','Hall-inward-rear-module.iam','LK-Hall-inward-rear-panel.ipt']:
  d=doc(O/name);health(d)
  report['affected'].append({'file':name,'references':[Path(f.FullFileName).relative_to(R).as_posix() for f in d.File.ReferencedFileDescriptors],'occurrences':[{'name':o.Name,'file':Path(o.Definition.Document.FullFileName).relative_to(R).as_posix(),'matrix_cm':array(o.Transformation).tolist(),'grounded':bool(o.Grounded)} for o in d.ComponentDefinition.Occurrences] if name.endswith('.iam') else []})
 donor=doc(R/'ElectronicsBox/TempController-v2/TempController-v2.iam')
 leaves=list(donor.ComponentDefinition.Occurrences.AllLeafOccurrences());case=next(o for o in leaves if Path(o.Definition.Document.FullFileName).name=='Case^Amass_XT60E-F.ipt')
 cp=app.TransientBRep.Copy(case.Definition.SurfaceBodies.Item(1));app.TransientBRep.Transform(cp,case.Transformation);cb=bounds(cp);center=cb.mean(0);near=[]
 for o in leaves:
  n=Path(o.Definition.Document.FullFileName).name
  if True:
   b=app.TransientBRep.Copy(o.Definition.SurfaceBodies.Item(1));app.TransientBRep.Transform(b,o.Transformation);bb=bounds(b);dist=np.linalg.norm(bb.mean(0)-center)
   near.append({'name':o.Name,'path':'/'.join(x.Name for x in o.OccurrencePath),'file':Path(o.Definition.Document.FullFileName).relative_to(R).as_posix(),'bounds_mm':bb.tolist(),'distance_to_xt_center_mm':float(dist)})
 report['TempController_XT60']={'case_bounds_mm':cb.tolist(),'nearest_fasteners':sorted(near,key=lambda x:x['distance_to_xt_center_mm'])[:10]}
 protected=['ElectronicsBox/esp32-ambient-logger/oled-screen-mount.ipt','ElectronicsBox/modular-sensor-box/sensor-box-oled-sleeve-trial.ipt','ElectronicsBox/esp32-current-logger/LK-Hall-inward-sleeve.ipt']
 report['protected_sources']={p:sha(R/p) for p in protected}
 # Saved old files stay outside the workspace until copied through Inventor.
 for name in ['LK-Hall-simple-oled-front-panel.ipt','Hall-simple-oled-display-module.iam','LK-Hall-inward-front-panel.ipt','Hall-inward-display-module.iam']:
  p=S/'pre-header'/name;p.parent.mkdir(exist_ok=True)
  p.write_bytes(subprocess.check_output(['git','show','0616daa:ElectronicsBox/esp32-current-logger/'+name]))
 report['old_front_revision']='0616daa'
 print(json.dumps(report['TempController_XT60'],indent=2),flush=True)
finally:
 for ext in ['.iam','.ipt']:
  for p in [d.FullFileName for d in app.Documents if d.FullFileName not in initial and d.Views.Count==0 and d.FullFileName.endswith(ext)]:
   try:d=next(d for d in app.Documents if d.FullFileName==p);d.ReleaseReference();d.Close(True)
   except Exception:pass
 app.SilentOperation=old
 report['remaining_task_background']=[d.FullFileName for d in app.Documents if d.FullFileName not in initial and d.Views.Count==0]
 (S/'preflight.json').write_text(json.dumps(report,indent=2)+'\n')
