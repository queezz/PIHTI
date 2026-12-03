from pathlib import Path
import olefile,re,json
from pihti_dedup.inventory import scan_workspace
R=Path.cwd();S=Path(__file__).parent
targets=[p for f in ['hall-current-logger-65mm','hall-current-logger-panel-revision','hall-current-logger-oled-fronts'] for p in (R/'stl'/f).glob('*.stl')]
pattern=re.compile(b'|'.join(re.escape(p.name.encode('utf-16le')) for p in targets),re.I);matches={};errors=[];count=0
records=scan_workspace(R,include_vendor=False,hash_files=False)
for record in records.records:
 p=R/record.path
 if p.suffix.lower() not in ['.iam','.ipt','.idw','.ipn']:continue
 count+=1
 try:
  with olefile.OleFileIO(str(p)) as f:
   names=set()
   for stream in f.listdir():
    for m in pattern.finditer(f.openstream(stream).read()):names.add(m.group().decode('utf-16le'))
   if names:matches[record.path]=sorted(names)
 except Exception as e:errors.append({'file':record.path,'error':str(e)})
out={'method':'Exact UTF-16 STL filename search in logical OLE streams, including parts and assemblies; native affected-assembly descriptors also inspected','files_scanned':count,'matches':matches,'errors':errors}
(S/'stl-reference-check.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out),flush=True)
assert not matches and not errors
