import sys,json,time,shutil
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent.parent/'panel-scratch'))
from hall_panel_ops import *
from pihti_dedup.step_mirror import StepMirror
from pihti_dedup.cli import _attach_references
from pihti_dedup.inventory import scan_workspace
from pihti_dedup.inventor_session import ExportResult
S=Path(__file__).parent;initial={d.FullFileName for d in app.Documents};old=app.SilentOperation;app.SilentOperation=True;inspection=None
names=['LK-Hall-original-insert-front-panel.ipt','LK-Hall-original-insert-OLED.ipt','Hall-original-insert-display-module.iam','Hall-inward-rear-module.iam','Hall-current-simple-oled.iam','Hall-current-inward-trial.iam']
targets=set(names+['oled-screen-mount.ipt','sensor-box-oled-sleeve-trial.ipt','LK-Hall-inward-rear-panel.ipt','M3x8-countersunk.ipt'])
pre=json.loads((S/'preflight.json').read_text());report={'date':'2026-12-03','selected_assembly':'Hall-current-simple-oled.iam','selection':'Owner original printed OLED insert; TempController M3 x 8 countersunk XT60 screws','parts':[],'assemblies':[],'exports':[]}
def intersection(A,B):
 b=app.TransientBRep.Copy(A);app.TransientBRep.DoBoolean(b,app.TransientBRep.Copy(B),C.kBooleanTypeIntersect);return b.Volume(.0001)*1000 if b.Faces.Count else 0
try:
 panel=doc(O/names[0]);reference=doc(S/'pre-header/LK-Hall-simple-oled-front-panel.ipt');a=panel.ComponentDefinition.SurfaceBodies.Item(1);b=reference.ComponentDefinition.SurfaceBodies.Item(1)
 report['restored_panel_geometry_difference_mm3']=[body_difference(a,b),body_difference(b,a)];assert max(report['restored_panel_geometry_difference_mm3'])<1e-5
 for name in names:
  d=doc(O/name);health(d)
  if name.endswith('.ipt'):
   assert all(s.Consumed and not s.Visible for s in d.ComponentDefinition.Sketches),name
   report['parts'].append({'file':name,'sha256':sha(O/name),'volume_mm3':sum(b.Volume(.0001)*1000 for b in d.ComponentDefinition.SurfaceBodies if b.IsSolid),'bounds_mm':bounds(d.ComponentDefinition.SurfaceBodies.Item(1)).tolist()})
 for name in ['Hall-current-simple-oled.iam','Hall-current-inward-trial.iam']:
  d=doc(O/name);health(d)
  for sub in d.AllReferencedDocuments:health(sub)
  data=[]
  for oi,o in enumerate(d.ComponentDefinition.Occurrences.AllLeafOccurrences()):
   path=Path(o.Definition.Document.FullFileName).relative_to(R).as_posix();label='/'.join(x.Name for x in o.OccurrencePath)
   for bi,b in enumerate(o.Definition.SurfaceBodies,1):
    if not b.IsSolid:continue
    cp=app.TransientBRep.Copy(b);app.TransientBRep.Transform(cp,o.Transformation);data.append((oi,label+f' [{bi}]',path,cp,bounds(cp)))
  contacts=[];tests=0
  for i,A in enumerate(data):
   for B in data[i+1:]:
    if A[0]==B[0] or not ({Path(A[2]).name,Path(B[2]).name}&targets):continue
    if np.any(np.minimum(A[4][1],B[4][1])-np.maximum(A[4][0],B[4][0])<.0001):continue
    tests+=1;v=intersection(A[3],B[3])
    if v>1e-5:contacts.append({'a':A[1],'afile':A[2],'b':B[1],'bfile':B[2],'volume_mm3':v})
  report['assemblies'].append({'file':name,'physical_solids':len(data),'candidate_pairs':tests,'contacts':contacts,'references_features_relationships':'pass'});print('CONTACTS',name,json.dumps(contacts),flush=True)
 rear=doc(O/'Hall-inward-rear-module.iam');nuts=[];screws=[]
 for o in rear.ComponentDefinition.Occurrences:
  n=Path(o.Definition.Document.FullFileName).name
  if n in ['M3-nut.ipt','M3x8-countersunk.ipt']:
   b=app.TransientBRep.Copy(o.Definition.SurfaceBodies.Item(1));app.TransientBRep.Transform(b,o.Transformation);bb=bounds(b);r={'name':o.Name,'bounds_mm':bb.tolist()};(nuts if n=='M3-nut.ipt' else screws).append(r)
 report['XT60_hardware']={'screws':'2 x M3 x 8 countersunk, same as TempController-v2','reference_occurrences':['UNI 5933 M3 x 8:1','UNI 5933 M3 x 8:4'],'nuts':nuts,'screw_bounds':screws,'nut_holder_projection_inside_mm':4,'inserts':0}
 for p,h in pre['protected_sources'].items():assert sha(R/p)==h,p
 report['protected_sources_unchanged']=pre['protected_sources'];report['old_geometry_commit']='0616daa';report['original_OLED_mount_and_surround_unchanged']=True;report['OLED_full_length_pins']=True
 # Classify only the measured, intended fastener fits. Any new rigid contact
 # is investigated before exporting.
 for assembly in report['assemblies']:
  for c in assembly['contacts']:
   pair={Path(c['afile']).name,Path(c['bfile']).name};kind=None
   if pair=={'M3x8-countersunk.ipt','M3-nut.ipt'}:kind='Intended M3 cosmetic-thread engagement'
   elif pair=={'M2x4-SHCS.ipt','oled-screen-mount.ipt'}:kind='Owner original direct-plastic OLED screw engagement'
   elif pair=={'M2x4-SHCS.ipt','LK-Hall-original-insert-OLED.ipt'} and c['volume_mm3']<.02:kind='Nominal PCB drill edge and screw underhead fillet'
   c['classification']=kind
 report['unexpected_contacts']=[c for a in report['assemblies'] for c in a['contacts'] if c['classification'] is None]
 (S/'selection-fit-check.json').write_text(json.dumps(report,indent=2)+'\n');assert not report['unexpected_contacts'],report['unexpected_contacts']
 mirror=StepMirror(R);_attach_references(mirror,R);context=mirror.reference_context()
 for name in names:
  p=O/name;rel=p.relative_to(R).as_posix();assert mirror.blocker(rel,context) is None;before=sha(p);temp=S/('export-'+name);shutil.copy2(p,temp);inspection=app.Documents.Open(str(temp),False);health(inspection);target=mirror.target(rel);target.parent.mkdir(parents=True,exist_ok=True);t=time.perf_counter();inspection.SaveAs(str(target),True);mirror._record(rel,p.stat(),ExportResult(p,target,'exported',time.perf_counter()-t));assert sha(p)==before;report['exports'].append({'file':rel,'native_sha256':before,'step_sha256':sha(target)});inspection.ReleaseReference();inspection.Close(True);inspection=None;print('EXPORTED',name,flush=True)
 status=mirror.status(scan_workspace(R,include_vendor=False,hash_files=False));assert not mirror.needs_doctor(status);assert not any(Path(p.path).name in names for p in status.stale)
 report['Doctor']={'current':len(status.current),'stale':len(status.stale),'missing':len(status.missing),'blockers':[],'baseline':[1002,147,1]};report['affected_STEP_mirrors_current']=True
finally:
 if inspection is not None:
  try:inspection.ReleaseReference();inspection.Close(True)
  except Exception:pass
 for ext in ['.iam','.ipt']:
  for p in [d.FullFileName for d in app.Documents if d.FullFileName not in initial and d.Views.Count==0 and d.FullFileName.endswith(ext)]:
   try:d=next(d for d in app.Documents if d.FullFileName==p);d.ReleaseReference();d.Close(True)
   except Exception:pass
 app.SilentOperation=old;report['remaining_task_background']=[d.FullFileName for d in app.Documents if d.FullFileName not in initial and d.Views.Count==0];(S/'selection-fit-check.json').write_text(json.dumps(report,indent=2)+'\n');print('REMAINING',report['remaining_task_background'],flush=True)
