"""Replace the Hall XT60 pocket roofs with printable, open-top M3 nut seats.

Run from the PIHTI workspace with --scratch outside Dropbox. Uses background
Inventor COM only. It edits the rear panel, verifies the nut loading path, and
exports the selected rear STL. The matching screws are the TempController's
M3 x 8 countersunk screws; this script does not change their poses.
"""
from pathlib import Path
import argparse
import json
import math
import os
import shutil
import time

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--workspace', type=Path, default=Path.cwd())
parser.add_argument('--scratch', type=Path, required=True)
args = parser.parse_args()
workspace = args.workspace.resolve()
scratch = args.scratch.resolve()
assert not scratch.is_relative_to(workspace), 'Scratch must be outside the repo'
scratch.mkdir(parents=True, exist_ok=True)
os.chdir(workspace)

from hall_panel_ops import *  # noqa: E402,F403
from pihti_dedup.step_mirror import StepMirror
from pihti_dedup.cli import _attach_references
from pihti_dedup.inventory import scan_workspace
from pihti_dedup.inventor_session import ExportResult
from OCP.STEPControl import STEPControl_Reader
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.StlAPI import StlAPI_Writer
import trimesh

initial = {d.FullFileName for d in app.Documents}
silent = app.SilentOperation
app.SilentOperation = True
inspection = None
report = {'date': '2026-12-03', 'nut_flats_mm': 5.5,
          'pocket_flats_mm': 6.0, 'clearance_per_flat_mm': 0.25,
          'nut_thickness_mm': 2.4, 'pocket_depth_mm': 2.6,
          'holder_height_inside_mm': 3.2, 'roof': False,
          'loading': 'Drop nuts into open hex seats from inside, then fit screws',
          'screws': 'TempController M3 x 8 countersunk', 'loading_check': []}
try:
    assert Path(app.DesignProjectManager.ActiveDesignProject.FullFileName) == R/'PIHTI.ipj'
    d = doc(O/'LK-Hall-inward-rear-panel.ipt')
    assert not (d.FullFileName in initial and d.Dirty)
    cd = d.ComponentDefinition
    d.SaveAs(str(scratch/'before-open-top-rear.ipt'), True)
    original = app.TransientBRep.Copy(cd.SurfaceBodies.Item(1))
    for name in ['Open inner sides of compact nut holders',
                 'Slide nuts in from the outside edges', 'Captured M3 nut seats',
                 'Open relief beside the connector', 'Open top M3 hex nut seats']:
        f = next((f for f in cd.Features if f.Name == name), None)
        if f is None:
            continue
        sketch_name = f.Definition.Profile.Parent.Name
        f.Delete(False, False, False)
        s = next((s for s in cd.Sketches if s.Name == sketch_name), None)
        if s is not None and not s.Consumed:
            s.Delete()
    cd.Parameters.UserParameters.Item('xt60_nut_holder_depth').Expression = '3.2 mm'
    cd.Parameters.UserParameters.Item('xt60_nut_pocket_flats').Expression = '6 mm'
    roof = next((p for p in cd.Parameters.UserParameters if p.Name == 'xt60_nut_rear_roof'), None)
    if roof is not None:
        roof.Delete()
    p = cd.WorkPlanes.Item('M3 nut front bearing face')
    s = sketch(cd, p, 'Open top hex pockets, 0.25 mm clearance per nut flat')
    radius = 6 / math.sqrt(3)
    for cx in [-12.5, 12.5]:
        vertices = [s.SketchPoints.Add(tg.CreatePoint2d(
            (cx + radius*math.cos(math.radians(t)))/10,
            (-19.5 + radius*math.sin(math.radians(t)))/10), False)
            for t in [30, 90, 150, 210, 270, 330]]
        fixed(s, [s.SketchLines.AddByTwoPoints(vertices[i], vertices[(i+1) % 6])
                  for i in range(6)])
    extrude(cd, s, 'Open top M3 hex nut seats', '2.6 mm', True, True)
    s = sketch(cd, p, 'Relief removes thin wall at the XT60 body')
    for cx, sign in [(-12.5, 1), (12.5, -1)]:
        rectangle(s, cx + sign*3.7, -19.5, 1.8, 4)
    extrude(cd, s, 'Open relief beside the connector', '2.6 mm', True, True)
    health(d)
    assert all(s.Consumed and not s.Visible for s in cd.Sketches)
    rear = doc(O/'Hall-inward-rear-module.iam')
    for o in rear.ComponentDefinition.Occurrences:
        if Path(o.Definition.Document.FullFileName).name != 'M3-nut.ipt':
            continue
        samples = []
        for offset in [0, 0.5, 1, 2, 4, 6]:
            nut = app.TransientBRep.Copy(o.Definition.SurfaceBodies.Item(1))
            m = array(o.Transformation)
            m[1, 3] -= offset/10
            app.TransientBRep.Transform(nut, matrix(m))
            common = app.TransientBRep.Copy(nut)
            app.TransientBRep.DoBoolean(common, app.TransientBRep.Copy(cd.SurfaceBodies.Item(1)), C.kBooleanTypeIntersect)
            v = common.Volume(.0001)*1000 if common.Faces.Count else 0
            assert v < 1e-5, (o.Name, offset, v)
            samples.append({'lift_inside_mm': offset, 'panel_overlap_mm3': v})
        report['loading_check'].append({'nut': o.Name, 'samples': samples})
    save_only(d)
    report['panel_sha256'] = sha(O/'LK-Hall-inward-rear-panel.ipt')
    mirror = StepMirror(R)
    _attach_references(mirror, R)
    context = mirror.reference_context()
    report['exports'] = []
    for name in ['LK-Hall-inward-rear-panel.ipt', 'Hall-inward-rear-module.iam',
                 'Hall-current-simple-oled.iam', 'Hall-current-inward-trial.iam']:
        path = O/name
        rel = path.relative_to(R).as_posix()
        assert mirror.blocker(rel, context) is None
        temp = scratch/('export-open-top-'+name)
        shutil.copy2(path, temp)
        inspection = app.Documents.Open(str(temp), False)
        health(inspection)
        target = mirror.target(rel)
        target.parent.mkdir(parents=True, exist_ok=True)
        started = time.perf_counter()
        inspection.SaveAs(str(target), True)
        mirror._record(rel, path.stat(), ExportResult(path, target, 'exported', time.perf_counter()-started))
        inspection.ReleaseReference()
        inspection.Close(True)
        inspection = None
        report['exports'].append({'source': rel, 'native_sha256': sha(path), 'step_sha256': sha(target)})
        print('EXPORTED', name, flush=True)
        if name.endswith('.ipt'):
            reader = STEPControl_Reader()
            assert int(reader.ReadFile(str(target))) == 1
            reader.TransferRoots()
            shape = reader.OneShape()
            BRepMesh_IncrementalMesh(shape, .025, False, math.radians(5), True).Perform()
            writer = StlAPI_Writer()
            writer.ASCIIMode = False
            raw = scratch/'open-top-rear-raw.stl'
            assert writer.Write(shape, str(raw))
            mesh = trimesh.load_mesh(raw, process=True)
            transform = np.array([[1,0,0,0],[0,0,1,2.5],[0,-1,0,3],[0,0,0,1]], dtype=float)
            mesh.apply_transform(transform)
            mesh.merge_vertices(digits_vertex=5)
            assert mesh.is_watertight and mesh.is_winding_consistent and mesh.volume > 0
            assert abs(mesh.bounds[0,2]) < 1e-4
            native_volume = cd.SurfaceBodies.Item(1).Volume(.0001)*1000
            assert abs(mesh.volume-native_volume)/native_volume < .001
            output = R/'stl/hall-current-logger-65mm/hall65-rear-panel.stl'
            mesh.export(output)
            report['print'] = {'file': output.relative_to(R).as_posix(), 'stl_sha256': sha(output),
                               'watertight': True, 'dimensions_mm': mesh.extents.tolist(),
                               'native_volume_mm3': native_volume, 'mesh_volume_mm3': float(mesh.volume),
                               'native_to_print_matrix_mm': transform.tolist()}
            print('REAR STL READY', output, flush=True)
    status = mirror.status(scan_workspace(R, include_vendor=False, hash_files=False))
    assert not mirror.needs_doctor(status)
    report['Doctor'] = {'current': len(status.current), 'stale': len(status.stale),
                        'missing': len(status.missing), 'blockers': []}
finally:
    if inspection is not None:
        try:
            inspection.ReleaseReference()
            inspection.Close(True)
        except Exception:
            pass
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
    (O/'hall-open-top-nut-seats-check.json').write_text(json.dumps(report, indent=2)+'\n')
