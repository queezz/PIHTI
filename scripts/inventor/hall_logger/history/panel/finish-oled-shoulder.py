from hall_panel_ops import *
d=doc(O/'LK-Hall-simple-oled-front-panel.ipt');cd=d.ComponentDefinition;params(cd,{'oled_middle_shoulder_clearance':'32.4 mm'});s=sketch(cd,plane(cd,3.35,'Original OLED intermediate shoulder datum'),'Original 32 mm intermediate mount shoulder');rectangle(s,0,-2.5,32.4,32.4);extrude(cd,s,'Clear original OLED intermediate shoulder','1 mm',False,True);save_only(d)
for name in ['Hall-simple-oled-display-module.iam','Hall-current-simple-oled.iam']:save_only(doc(O/name))
p=O/'hall-simple-oled-check.json';r=json.loads(p.read_text());r['intermediate_shoulder_clearance_mm']=[32.4,32.4];r['intermediate_shoulder_clearance_depth_mm']=1;r['remaining_30mm_guide_depth_mm']=2;p.write_text(json.dumps(r,indent=2)+'\n')
p=O/'hall-xt60-insert-check.json';r=json.loads(p.read_text());r['seat_side_clearance_mm']=.15;p.write_text(json.dumps(r,indent=2)+'\n')
print('FINISHED OLED SHOULDER',flush=True)
