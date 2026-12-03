from pathlib import Path
import json,hashlib,shutil,trimesh
R=Path.cwd();S=Path(__file__).parent;T=R/'stl/hall-current-logger-65mm';O=R/'ElectronicsBox/esp32-current-logger';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
refs=json.loads((S/'stl-reference-check.json').read_text());assert not refs['matches'] and not refs['errors']
native=json.loads((S/'selection-fit-check.json').read_text());assert max(native['restored_panel_geometry_difference_mm3'])<1e-5
original=json.loads((S/'original-fit-check.json').read_text());assert original['relative_pose_difference']<1e-12
for a in native['assemblies']:
 for c in a['contacts']:
  pair={Path(c['afile']).name,Path(c['bfile']).name}
  if pair=={'M3x8-countersunk.ipt','M3-nut.ipt'}:c['classification']='Intended cosmetic-thread engagement'
  elif pair=={'oled-screen-mount.ipt','sensor-box-oled-sleeve-trial.ipt'}:
   assert abs(c['volume_mm3']-original['owner_fixture']['overlap_mm3'])<.001
   c['classification']='Owner original holder grip contact; exact original relative pose and overlap'
  elif pair=={'M2x4-SHCS.ipt','LK-Hall-original-insert-OLED.ipt'}:
   assert c['volume_mm3']<.0286
   c['classification']='Owner original nominal screw and PCB rim contact, measured previously in 2026-10-27 OLED alignment'
  else:assert c['classification'] is not None,c
native['unexpected_contacts']=[c for a in native['assemblies'] for c in a['contacts'] if c['classification'] is None];assert not native['unexpected_contacts'];native['original_holder_fit']=original
(S/'selection-fit-check.json').write_text(json.dumps(native,indent=2)+'\n')
old=json.loads((R/'stl/hall-current-logger-panel-revision/export-manifest.json').read_text());new=json.loads((R/'stl/hall-current-logger-oled-fronts/export-manifest.json').read_text())
front=next(x for x in old['parts'] if x['file']=='hall-front-simple-oled.stl');rear=next(x for x in new['parts'] if x['file']=='hall-oled-fronts-rear-nut-traps.stl')
assert sha(O/'LK-Hall-inward-rear-panel.ipt')==rear['source_sha256']
A=T/'alternatives/original-pcb';A.mkdir(parents=True,exist_ok=True)
if not (A/'export-manifest.json').exists():
 shutil.copy2(T/'export-manifest.json',A/'export-manifest.json');shutil.copy2(T/'README.md',A/'README.md');shutil.copy2(T/'print-orientations.png',A/'print-orientations.png')
for oldfile,dst in [('hall65-front-panel.stl','hall65-original-PCB-front.stl'),('hall65-rear-panel.stl','hall65-original-rear-loose-nuts.stl'),('hall65-key.stl','hall65-key.stl'),('hall65-oled-spacer-2p54mm.stl','hall65-oled-spacer-2p54mm.stl'),('hall65-oled-spacer-2p52mm.stl','hall65-oled-spacer-2p52mm.stl')]:
 if not (A/dst).exists():shutil.move(T/oldfile,A/dst)
out=[]
for meta,folder,name,source in [(front,R/'stl/hall-current-logger-panel-revision','hall65-front-panel.stl',O/'LK-Hall-original-insert-front-panel.ipt'),(rear,R/'stl/hall-current-logger-oled-fronts','hall65-rear-panel.stl',O/'LK-Hall-inward-rear-panel.ipt')]:
 assert sha(folder/meta['file'])==meta['stl_sha256'];shutil.copy2(folder/meta['file'],T/name);m=trimesh.load_mesh(T/name,process=True);assert m.is_watertight and m.is_winding_consistent and m.volume>0 and abs(m.bounds[0,2])<1e-4
 record=dict(meta);record.update({'file':name,'source':source.relative_to(R).as_posix(),'source_sha256':sha(source),'stl_sha256':sha(T/name),'selection':'CURRENT PRINT','source_geometry_preserved':True});out.append(record)
(S/'selected-panels.json').write_text(json.dumps({'date':'2026-12-03','assembly':'ElectronicsBox/esp32-current-logger/Hall-current-simple-oled.iam','parts':out},indent=2)+'\n')
print('READY TO PRINT: stl/hall-current-logger-65mm/hall65-front-panel.stl; hall65-rear-panel.stl',flush=True)
