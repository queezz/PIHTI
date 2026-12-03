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
report=json.loads((S/'selection-fit-check.json').read_text());assert not report['unexpected_contacts'];assert report['original_holder_fit']['relative_pose_difference']<1e-12
try:
 for p,h in report['protected_sources_unchanged'].items():assert sha(R/p)==h
 for part in report['parts']:assert sha(O/part['file'])==part['sha256']
 mirror=StepMirror(R);_attach_references(mirror,R);context=mirror.reference_context();report['exports']=[]
 for name in names:
  p=O/name;rel=p.relative_to(R).as_posix();assert mirror.blocker(rel,context) is None;before=sha(p);temp=S/('export-'+name);shutil.copy2(p,temp);inspection=app.Documents.Open(str(temp),False);health(inspection);target=mirror.target(rel);target.parent.mkdir(parents=True,exist_ok=True);t=time.perf_counter();inspection.SaveAs(str(target),True);mirror._record(rel,p.stat(),ExportResult(p,target,'exported',time.perf_counter()-t));assert sha(p)==before;report['exports'].append({'file':rel,'native_sha256':before,'step_sha256':sha(target)});inspection.ReleaseReference();inspection.Close(True);inspection=None;print('EXPORTED',name,flush=True)
 status=mirror.status(scan_workspace(R,include_vendor=False,hash_files=False));assert not mirror.needs_doctor(status);assert not any(Path(p.path).name in names for p in status.stale)
 report['Doctor']={'current':len(status.current),'stale':len(status.stale),'missing':len(status.missing),'blockers':[],'baseline':[1002,147,1]};report['affected_STEP_mirrors_current']=True
 for s,n in zip(sorted(report['XT60_hardware']['screw_bounds'],key=lambda x:x['bounds_mm'][0][0]),sorted(report['XT60_hardware']['nuts'],key=lambda x:x['bounds_mm'][0][0])):
  a=s['bounds_mm'];b=n['bounds_mm'];s['nut_engagement_mm']=min(a[1][1],b[1][1])-max(a[0][1],b[0][1]);s['tip_past_nut_mm']=b[0][1]-a[0][1];assert s['nut_engagement_mm']>2.3
finally:
 if inspection is not None:
  try:inspection.ReleaseReference();inspection.Close(True)
  except Exception:pass
 for ext in ['.iam','.ipt']:
  for p in [d.FullFileName for d in app.Documents if d.FullFileName not in initial and d.Views.Count==0 and d.FullFileName.endswith(ext)]:
   try:d=next(d for d in app.Documents if d.FullFileName==p);d.ReleaseReference();d.Close(True)
   except Exception:pass
 app.SilentOperation=old;report['remaining_task_background']=[d.FullFileName for d in app.Documents if d.FullFileName not in initial and d.Views.Count==0]
 (S/'selection-fit-check.json').write_text(json.dumps(report,indent=2)+'\n')
 if report.get('affected_STEP_mirrors_current'):(O/'hall-selected-simple-fit-check.json').write_text(json.dumps(report,indent=2)+'\n')
 print('REMAINING',report['remaining_task_background'],flush=True)
