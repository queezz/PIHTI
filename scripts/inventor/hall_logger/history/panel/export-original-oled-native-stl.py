from hall_panel_ops import *
initial={d.FullFileName for d in app.Documents};old=app.SilentOperation;app.SilentOperation=True
try:
 translator=app.ApplicationAddIns.ItemById('{533E9A98-FC3B-11D4-8E7E-0010B541CD80}');print('TRANSLATOR',translator.DisplayName,flush=True)
 for path,name in [(R/'ElectronicsBox/esp32-ambient-logger/oled-screen-mount.ipt','original-oled-mount'),(R/'ElectronicsBox/modular-sensor-box/sensor-box-oled-sleeve-trial.ipt','original-oled-sleeve')]:
  d=doc(path);health(d);context=app.TransientObjects.CreateTranslationContext();context.Type=C.kFileBrowseIOMechanism;options=app.TransientObjects.CreateNameValueMap();print('HASOPTIONS',translator.HasSaveCopyAsOptions(d,context,options),flush=True)
  print('DEFAULTS',[(options.Name(i),options.Value[options.Name(i)]) for i in range(1,options.Count+1)],flush=True)
  options.Value['ExportUnits']=5;options.Value['Resolution']=0;options.Value['OutputFileType']=0
  data=app.TransientObjects.CreateDataMedium();data.FileName=str(S/(name+'-native.stl'));translator.SaveCopyAs(d,context,options,data);print('EXPORTED',name,flush=True)
finally:
 app.SilentOperation=old
 for d in list(app.Documents):
  if d.FullFileName not in initial and d.Views.Count==0:
   try:d.ReleaseReference();d.Close(True)
   except Exception:pass
 print('REMAINING',[(d.FullFileName,d.Views.Count) for d in app.Documents if d.FullFileName not in initial],flush=True)
