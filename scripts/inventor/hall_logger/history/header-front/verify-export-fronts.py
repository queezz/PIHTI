import sys,time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent.parent/'panel-scratch'))
from hall_panel_ops import *
from pihti_dedup.step_mirror import StepMirror
from pihti_dedup.cli import _attach_references
from pihti_dedup.inventory import scan_workspace
from pihti_dedup.inventor_session import ExportResult
S=Path(__file__).parent;app.SilentOperation=True;inspection=None
newnames=['LK-Hall-OLED-096-reference.ipt','LK-Hall-OLED-096-headerless.ipt','LK-Hall-OLED-female-socket.ipt','LK-Hall-OLED-male-header.ipt','LK-Hall-OLED-socket-standoff.ipt','LK-Hall-OLED-socket-standoff-lower.ipt','LK-Hall-OLED-M1_6x16-socket-screw.ipt','LK-Hall-front-M2x12-SHCS.ipt','LK-Hall-socketed-OLED-bezel.ipt','Hall-socketed-OLED-mount.iam','LK-Hall-inward-front-panel.ipt','LK-Hall-simple-oled-front-panel.ipt','Hall-inward-display-module.iam','Hall-simple-oled-display-module.iam','LK-Hall-inward-rear-panel.ipt','Hall-inward-rear-module.iam','LK-Hall-socketed-captive-key.ipt','Hall-current-inward-trial.iam','Hall-current-simple-oled.iam']
targets=set(newnames+['LK-Hall-captive-key.ipt']);report={'assemblies':[],'parts':[],'exports':[]}
def volume(A,B):
 t=app.TransientBRep.Copy(A);app.TransientBRep.DoBoolean(t,app.TransientBRep.Copy(B),C.kBooleanTypeIntersect);return t.Volume(.0001)*1000 if t.Faces.Count else 0
try:
 for name in newnames:
  d=doc(O/name);health(d)
  if name.endswith('.ipt'):
   assert all(s.Consumed and not s.Visible for s in d.ComponentDefinition.Sketches),name;report['parts'].append({'file':name,'sha256':sha(O/name),'volume_mm3':sum(b.Volume(.0001)*1000 for b in d.ComponentDefinition.SurfaceBodies if b.IsSolid),'bounds_mm':bounds(d.ComponentDefinition.SurfaceBodies.Item(1)).tolist()})
 for name in ['Hall-current-simple-oled.iam','Hall-current-inward-trial.iam']:
  a=doc(O/name);health(a);data=[]
  for oi,o in enumerate(a.ComponentDefinition.Occurrences.AllLeafOccurrences()):
   path=Path(o.Definition.Document.FullFileName).relative_to(R).as_posix();label='/'.join(x.Name for x in o.OccurrencePath)
   for bi,b in enumerate(o.Definition.SurfaceBodies,1):
    if not b.IsSolid:continue
    cp=app.TransientBRep.Copy(b);app.TransientBRep.Transform(cp,o.Transformation);data.append((oi,label+f' [{bi}]',path,cp,bounds(cp)))
  contacts=[];tests=0
  for i,A in enumerate(data):
   for B in data[i+1:]:
    if A[0]==B[0] or not(Path(A[2]).name in targets or Path(B[2]).name in targets):continue
    if np.any(np.minimum(A[4][1],B[4][1])-np.maximum(A[4][0],B[4][0])<1e-4):continue
    tests+=1;v=volume(A[3],B[3])
    if v>1e-5:contacts.append({'a':A[1],'afile':A[2],'b':B[1],'bfile':B[2],'volume_mm3':v})
  report['assemblies'].append({'file':name,'physical_solids':len(data),'candidate_pairs':tests,'contacts':contacts,'native_references_features_relationships':'pass'});print('FULL BOX',name,json.dumps(contacts),flush=True)
  if name=='Hall-current-inward-trial.iam':
   # Convert the full-box cap shift to world coordinates (local +Y is world -Y).
   fixed=[x for x in data if Path(x[2]).name in ['LK-Hall-inward-front-panel.ipt','LK-Hall-socketed-OLED-bezel.ipt']];motions=[]
   for A in [x for x in data if Path(x[2]).name=='LK-Hall-socketed-captive-key.ipt']:
    for dy in [0,-.25,-.4,.2,.3]:
     b=app.TransientBRep.Copy(A[3]);m=tg.CreateMatrix();m.SetTranslation(tg.CreateVector(0,-dy/10,0),False);app.TransientBRep.Transform(b,m);v={Path(F[2]).name:volume(b,F[3]) for F in fixed};assert v['LK-Hall-socketed-OLED-bezel.ipt']<1e-5;assert (v['LK-Hall-inward-front-panel.ipt']<1e-5 if dy<=.2 else v['LK-Hall-inward-front-panel.ipt']>1e-3);motions.append({'key':A[1],'outward_displacement_mm':dy,'intersections_mm3':v})
   report['cap_motion']=motions
 for a in report['assemblies']:
  for c in a['contacts']:
   af=Path(c['afile']).name;bf=Path(c['bfile']).name;pair={af,bf};kind=None
   if pair=={'LK-Hall-simple-oled-front-panel.ipt','M2x3-SHCS.ipt'}:kind='Intended M2 direct-plastic engagement'
   elif pair=={'LK-Hall-socketed-OLED-bezel.ipt','LK-Hall-front-M2x12-SHCS.ipt'}:kind='Intended M2 direct-plastic engagement'
   elif pair=={'LK-Hall-OLED-096-reference.ipt','M2x3-SHCS.ipt'} and c['volume_mm3']<.02:kind='Nominal PCB drill edge / standard screw underhead fillet contact'
   elif pair=={'LK-Hall-OLED-M1_6x16-socket-screw.ipt','LK-OLED-M1_6-hex-nut.ipt'}:kind='Intended cosmetic-thread engagement'
   elif pair=={'LK-Hall-OLED-female-socket.ipt','LK-Hall-OLED-male-header.ipt'}:kind='Mated standard contacts inside generic female socket model'
   elif pair=={'LK-Hall-OLED-096-headerless.ipt','LK-Hall-OLED-male-header.ipt'} and abs(c['volume_mm3']-.258048)<1e-5:kind='Intended header pin to OLED solder pad joint'
   elif pair=={'LK-Hall-socketed-captive-key.ipt','LK-front-panel-revA.ipt'} and abs(c['volume_mm3']-.28817531547587155)<1e-5:kind='Unchanged original switch socket contact'
   c['classification']=kind
 unexpected=[c for a in report['assemblies'] for c in a['contacts'] if c['classification'] is None];report['unexpected_contacts']=unexpected;(O/'hall-oled-fronts-fit-check.json').write_text(json.dumps(report,indent=2)+'\n');assert not unexpected,unexpected
 # Final native saves, followed by saved-file mirror exports; no shared source save.
 for name in ['Hall-socketed-OLED-mount.iam','Hall-inward-display-module.iam','Hall-simple-oled-display-module.iam','Hall-inward-rear-module.iam','Hall-current-inward-trial.iam','Hall-current-simple-oled.iam']:save_only(doc(O/name))
 mirror=StepMirror(R);_attach_references(mirror,R);ctx=mirror.reference_context()
 for name in newnames:
  path=O/name;rel=path.relative_to(R).as_posix();assert mirror.blocker(rel,ctx) is None;original_sha=sha(path);temp=S/('export-'+name);shutil.copy2(path,temp);inspection=app.Documents.Open(str(temp),False);health(inspection);target=mirror.target(rel);target.parent.mkdir(parents=True,exist_ok=True);t=time.perf_counter();inspection.SaveAs(str(target),True);mirror._record(rel,path.stat(),ExportResult(path,target,'exported',time.perf_counter()-t));assert sha(path)==original_sha;report['exports'].append({'file':rel,'native_sha256':original_sha,'step_sha256':sha(target)});inspection.ReleaseReference();inspection.Close(True);inspection=None;print('EXPORTED',name,flush=True)
 status=mirror.status(scan_workspace(R,include_vendor=False,hash_files=False));assert not mirror.needs_doctor(status);assert not any(Path(x.path).name in set(newnames) for x in status.stale);report['doctor']={'current':len(status.current),'stale':len(status.stale),'missing':len(status.missing),'blockers':[],'baseline':[991,147,1]};report['printed_sleeve_sha256_unchanged']=sha(O/'LK-Hall-inward-sleeve.ipt');report['source_OLED_sha256_unchanged']=sha(R/'ElectronicsBox/esp32-ambient-logger/STEPs/OLED-128x64-0.96.ipt');(O/'hall-oled-fronts-fit-check.json').write_text(json.dumps(report,indent=2)+'\n');print('FINAL NATIVE PASS',report['doctor'],flush=True)
finally:
 if inspection is not None:
  try:inspection.ReleaseReference();inspection.Close(True)
  except Exception:pass
 app.SilentOperation=False
 for ext in ['.iam','.ipt']:
  for path in [d.FullFileName for d in app.Documents if d.Views.Count==0 and d.FullFileName.endswith(ext)]:
   try:d=next(d for d in app.Documents if d.FullFileName==path);d.ReleaseReference();d.Close(True)
   except Exception:pass
 for d in list(app.Documents):
  if not d.FullFileName and d.Views.Count==0:d.Close(True)
 print('REMAINING TASK BACKGROUND',[(d.FullFileName,d.Views.Count) for d in app.Documents if d.Views.Count==0],flush=True)
