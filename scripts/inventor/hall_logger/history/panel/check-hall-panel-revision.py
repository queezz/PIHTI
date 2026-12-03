from hall_panel_ops import *
initial={d.FullFileName for d in app.Documents};old=app.SilentOperation;app.SilentOperation=True
changed={'LK-Hall-inward-rear-panel.ipt','LK-Hall-inward-front-panel.ipt','LK-Hall-captive-key.ipt','LK-Hall-simple-oled-front-panel.ipt'}
def overlap(A,B):
 if np.any(np.minimum(A[4][1],B[4][1])-np.maximum(A[4][0],B[4][0])<.0001):return 0
 t=app.TransientBRep.Copy(A[3]);app.TransientBRep.DoBoolean(t,app.TransientBRep.Copy(B[3]),C.kBooleanTypeIntersect);return t.Volume(.0001)*1000 if t.Faces.Count else 0
report={'assemblies':[],'button_motion':[]}
try:
 for name in ['Hall-current-inward-trial.iam','Hall-current-simple-oled.iam']:
  a=doc(O/name);health(a);bad=[]
  for d in a.AllReferencedDocuments:
   health(d)
  data=[];leaves=list(a.ComponentDefinition.Occurrences.AllLeafOccurrences())
  for oi,o in enumerate(leaves):
   path=Path(o.Definition.Document.FullFileName).relative_to(R).as_posix();label='/'.join(x.Name for x in o.OccurrencePath)
   for b in o.Definition.SurfaceBodies:
    if not b.IsSolid:continue
    cp=app.TransientBRep.Copy(b);app.TransientBRep.Transform(cp,o.Transformation);data.append((oi,label,path,cp,bounds(cp)))
  contacts=[];tests=0
  for i,A in enumerate(data):
   for B in data[i+1:]:
    if A[0]==B[0] or not(Path(A[2]).name in changed or Path(B[2]).name in changed):continue
    if np.any(np.minimum(A[4][1],B[4][1])-np.maximum(A[4][0],B[4][0])<.0001):continue
    tests+=1;v=overlap(A,B)
    if v>1e-5:contacts.append({'a':A[1],'afile':A[2],'b':B[1],'bfile':B[2],'mm3':v})
  r={'assembly':name,'leaves':len(leaves),'solid_bodies':len(data),'boolean_candidates':tests,'contacts':contacts,'missing_references':[],'unhealthy_features_or_relationships':[]};report['assemblies'].append(r);print(name,'CONTACTS',json.dumps(contacts),flush=True)
 # Move only transient cap geometry; the native assembly's fitted switch position stays put.
 a=doc(O/'Hall-inward-display-module.iam');panel=next(o for o in a.ComponentDefinition.Occurrences if Path(o.Definition.Document.FullFileName).name=='LK-Hall-inward-front-panel.ipt');pb=app.TransientBRep.Copy(panel.Definition.SurfaceBodies.Item(1));app.TransientBRep.Transform(pb,panel.Transformation);P=(0,'panel','',pb,bounds(pb))
 for o in [o for o in a.ComponentDefinition.Occurrences if o.Name.startswith('Finger key')]:
  for dy in [0,-.25,-.4,.2,.3]:
   cp=app.TransientBRep.Copy(o.Definition.SurfaceBodies.Item(1));m=array(o.Transformation);m[1,3]+=dy/10;app.TransientBRep.Transform(cp,matrix(m));A=(1,o.Name,'',cp,bounds(cp));v=overlap(A,P);report['button_motion'].append({'key':o.Name,'displacement_outward_mm':dy,'panel_intersection_mm3':v})
   assert (v<1e-5 if dy<=.2 else v>1e-3),(o.Name,dy,v)
 for name in sorted(changed):
  d=doc(O/name);health(d);assert all(s.Consumed and not s.Visible for s in d.ComponentDefinition.Sketches),(name,[(s.Name,s.Consumed,s.Visible) for s in d.ComponentDefinition.Sketches]);print('CLEAN SKETCH TREE',name,flush=True)
 (O/'hall-panel-revision-fit-check.json').write_text(json.dumps(report,indent=2)+'\n');print('CHECK SAVED',flush=True)
finally:app.SilentOperation=old;cleanup(initial)
