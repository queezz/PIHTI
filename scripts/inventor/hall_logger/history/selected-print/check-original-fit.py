import sys,json,numpy as np
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent.parent/'panel-scratch'))
from hall_panel_ops import *
S=Path(__file__).parent;initial={d.FullFileName for d in app.Documents};old=app.SilentOperation;app.SilentOperation=True;r={}
def pair(d):
 wanted=['oled-screen-mount.ipt','sensor-box-oled-sleeve-trial.ipt'];out={}
 for o in d.ComponentDefinition.Occurrences.AllLeafOccurrences():
  n=Path(o.Definition.Document.FullFileName).name
  if n in wanted:
   b=app.TransientBRep.Copy(o.Definition.SurfaceBodies.Item(1));app.TransientBRep.Transform(b,o.Transformation);out[n]=(o,b)
 assert set(out)==set(wanted),(d.DisplayName,list(out))
 a,b=[out[n] for n in wanted];cp=app.TransientBRep.Copy(a[1]);app.TransientBRep.DoBoolean(cp,app.TransientBRep.Copy(b[1]),C.kBooleanTypeIntersect)
 return {'relative_matrix_cm':(np.linalg.inv(array(a[0].Transformation))@array(b[0].Transformation)).tolist(),'overlap_mm3':cp.Volume(.0001)*1000 if cp.Faces.Count else 0,'overlap_bounds_mm':bounds(cp).tolist() if cp.Faces.Count else []}
try:
 for name,p in [('owner_fixture',R/'ElectronicsBox/modular-sensor-box/SensorBox-panel-fit.iam'),('Hall_front',O/'Hall-original-insert-display-module.iam')]:
  d=doc(p);health(d);r[name]=pair(d)
 r['relative_pose_difference']=float(np.max(abs(np.array(r['owner_fixture']['relative_matrix_cm'])-np.array(r['Hall_front']['relative_matrix_cm']))))
 print(json.dumps(r,indent=2),flush=True)
finally:
 for ext in ['.iam','.ipt']:
  for p in [d.FullFileName for d in app.Documents if d.FullFileName not in initial and d.Views.Count==0 and d.FullFileName.endswith(ext)]:
   try:d=next(d for d in app.Documents if d.FullFileName==p);d.ReleaseReference();d.Close(True)
   except Exception:pass
 app.SilentOperation=old;(S/'original-fit-check.json').write_text(json.dumps(r,indent=2)+'\n')
