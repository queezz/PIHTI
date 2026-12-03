"""Check the current rear against both saved full Hall boxes, without editing.

Run from the PIHTI root using the external pihti-dedup environment. Results are
stored with the Hall native files. Only task-acquired background documents close.
"""
from pathlib import Path
import json
from hall_panel_ops import *

initial = {d.FullFileName for d in app.Documents}
silent = app.SilentOperation
app.SilentOperation = True
report = {'date': '2026-12-03', 'panel': 'LK-Hall-inward-rear-panel.ipt',
          'panel_sha256': sha(O/'LK-Hall-inward-rear-panel.ipt'), 'assemblies': []}
try:
    assert Path(app.DesignProjectManager.ActiveDesignProject.FullFileName) == R/'PIHTI.ipj'
    for name in ['Hall-current-simple-oled.iam', 'Hall-current-inward-trial.iam']:
        d = doc(O/name)
        health(d)
        leaves = []
        panel = None
        for oi, o in enumerate(d.ComponentDefinition.Occurrences.AllLeafOccurrences()):
            file = Path(o.Definition.Document.FullFileName).name
            for body in o.Definition.SurfaceBodies:
                if not body.IsSolid:
                    continue
                cp = app.TransientBRep.Copy(body)
                app.TransientBRep.Transform(cp, o.Transformation)
                item = (oi, o.Name, file, cp, bounds(cp))
                leaves.append(item)
                if file == report['panel']:
                    panel = item
        assert panel is not None
        contacts = []
        candidates = 0
        for body in leaves:
            if body[0] == panel[0]:
                continue
            if np.any(np.minimum(body[4][1], panel[4][1]) - np.maximum(body[4][0], panel[4][0]) < .0001):
                continue
            candidates += 1
            cp = app.TransientBRep.Copy(panel[3])
            app.TransientBRep.DoBoolean(cp, app.TransientBRep.Copy(body[3]), C.kBooleanTypeIntersect)
            volume = cp.Volume(.0001)*1000 if cp.Faces.Count else 0
            if volume > 1e-5:
                contacts.append({'component': body[1], 'file': body[2], 'overlap_mm3': volume})
        assert not contacts, contacts
        report['assemblies'].append({'file': name, 'physical_solids': len(leaves),
                                     'candidates': candidates, 'contacts': contacts,
                                     'reference_and_relationship_health': 'pass'})
        print('FULL REAR CHECK PASSED', name, flush=True)
finally:
    for suffix in ['.iam', '.ipt']:
        for path in [d.FullFileName for d in app.Documents
                     if d.FullFileName not in initial and d.Views.Count == 0 and d.FullFileName.endswith(suffix)]:
            try:
                acquired = next(d for d in app.Documents if d.FullFileName == path)
                acquired.ReleaseReference()
                acquired.Close(True)
            except Exception:
                pass
    app.SilentOperation = silent
    report['remaining_task_background'] = [d.FullFileName for d in app.Documents
                                           if d.FullFileName not in initial and d.Views.Count == 0]
    (O/'hall-selected-rear-full-check.json').write_text(json.dumps(report, indent=2)+'\n')
