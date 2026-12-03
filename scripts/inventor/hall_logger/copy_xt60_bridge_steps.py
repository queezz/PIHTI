"""Copy the tested TempController XT60 seat, including both FDM bridge steps.

The component-relative transform preserves the Hall connector and screw poses.
The donor's initial empty recess is clipped by the Hall's unchanged 3 mm panel;
its two actual bridge stages remain unscaled. No screen/UI access is used.
"""


def main():
    import argparse
    import json
    import shutil
    import time
    from pathlib import Path

    import numpy as np

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scratch", type=Path, required=True)
    args = parser.parse_args()
    scratch = args.scratch.resolve()
    assert not scratch.is_relative_to(Path.cwd().resolve())
    scratch.mkdir(parents=True, exist_ok=True)
    from hall_panel_ops import (
        C,
        O,
        R,
        app,
        array,
        base_solid,
        body_difference,
        bounds,
        col,
        doc,
        health,
        matrix,
        save_only,
        sha,
        tg,
    )  # noqa: E402

    from pihti_dedup.cli import _attach_references
    from pihti_dedup.inventor_session import ExportResult
    from pihti_dedup.inventory import scan_workspace
    from pihti_dedup.step_mirror import StepMirror

    initial = {d.FullFileName for d in app.Documents}
    silent = app.SilentOperation
    app.SilentOperation = True
    inspection = None
    transaction = None
    report = {
        "date": "2026-12-03",
        "donor": "ElectronicsBox/TempController-v2/tc-back-panel-150W.ipt",
        "panel": "ElectronicsBox/esp32-current-logger/LK-Hall-inward-rear-panel.ipt",
        "copied_features": ["XT60", "Hole7", "Extrusion17", "Extrusion19", "Extrusion20"],
        "bridge_stage_depths_mm": [0.6, 0.3],
        "scaled": False,
    }
    try:
        assert Path(app.DesignProjectManager.ActiveDesignProject.FullFileName) == R / "PIHTI.ipj"
        source = doc(R / report["donor"])
        health(source)
        report["donor_sha256"] = sha(R / report["donor"])
        donor = doc(R / "ElectronicsBox/TempController-v2/TempController-v2.iam")
        dp = next(
            o
            for o in donor.ComponentDefinition.Occurrences
            if Path(o.Definition.Document.FullFileName).name == "tc-back-panel-150W.ipt"
        )
        dc = next(
            o
            for o in donor.ComponentDefinition.Occurrences
            if Path(o.Definition.Document.FullFileName).name == "Amass_XT60E-F.iam"
        )
        donor_connector_to_panel = np.linalg.inv(array(dp.Transformation)) @ array(
            dc.Transformation
        )
        rear = doc(O / "Hall-inward-rear-module.iam")
        hc = next(
            o
            for o in rear.ComponentDefinition.Occurrences
            if Path(o.Definition.Document.FullFileName).name == "Amass_XT60E-F.iam"
        )
        transform = array(hc.Transformation) @ np.linalg.inv(donor_connector_to_panel)
        report["donor_to_Hall_matrix_cm"] = transform.tolist()
        report["connector_pose_cm_unchanged"] = array(hc.Transformation).tolist()
        # The source print direction (+Z) must become the Hall print direction (-Y).
        assert np.allclose(transform[:3, 2], [0, -1, 0], atol=1e-8), transform
        donor_bed = np.linalg.inv(transform) @ np.array([0, 0.3, -1.95, 1])
        donor_inside = np.linalg.inv(transform) @ np.array([0, 0, -1.95, 1])
        z0, z1 = sorted([donor_bed[2], donor_inside[2]])
        report["donor_axial_crop_mm"] = [float(z0 * 10), float(z1 * 10)]
        report["bridge_start_heights_above_bed_mm"] = [
            float((z - 0.0 - z0) * 10) for z in [0.24, 0.27, 0.3]
        ]
        assert z0 < 0.24 < 0.27 < 0.3 < z1
        box = tg.CreateBox()
        box.MinPoint = tg.CreatePoint(-5.3, -1.6, z0)
        box.MaxPoint = tg.CreatePoint(-3.4, 2.2, z1)
        negative = app.TransientBRep.CreateSolidBlock(box)
        app.TransientBRep.DoBoolean(
            negative,
            app.TransientBRep.Copy(source.ComponentDefinition.SurfaceBodies.Item(1)),
            C.kBooleanTypeDifference,
        )
        report["copied_negative_volume_mm3"] = negative.Volume(0.0001) * 1000
        app.TransientBRep.Transform(negative, matrix(transform))
        d = doc(R / report["panel"])
        assert not (d.FullFileName in initial and d.Dirty)
        cd = d.ComponentDefinition
        assert not any(
            f.Name == "Tested XT60 seat with 0.6 and 0.3 mm bridge steps" for f in cd.Features
        ), "Bridge repair already exists; run the read-only verification instead."
        health(d)
        before = app.TransientBRep.Copy(cd.SurfaceBodies.Item(1))
        before_bounds = bounds(before)
        d.SaveAs(str(scratch / "before-tested-bridge-rear.ipt"), True)
        transaction = app.TransactionManager.StartTransaction(
            d, "Copy actual tested XT60 bridge steps"
        )
        for name in [
            "Recessed XT60 flange seat",
            "TempController XT60 seat, polarized corners and screw seats",
            "Finished XT60 negative from tc-back-panel-150W",
        ]:
            f = next((f for f in cd.Features if f.Name == name), None)
            if f is None:
                continue
            try:
                sketch_name = f.Definition.Profile.Parent.Name
            except Exception:
                sketch_name = None
            f.Delete(False, False, False)
            if sketch_name:
                s = next((s for s in cd.Sketches if s.Name == sketch_name), None)
                if s is not None and not s.Consumed:
                    s.Delete()
        assert cd.SurfaceBodies.Count == 1
        base = cd.SurfaceBodies.Item(1)
        tool = base_solid(d, negative, "Exact TempController XT60 negative with both bridge stages")
        f = cd.Features.CombineFeatures.Add(
            base, col(list(tool.SurfaceBodies)), C.kCutOperation, False
        )
        f.Name = "Tested XT60 seat with 0.6 and 0.3 mm bridge steps"
        health(d)
        assert cd.SurfaceBodies.Count == 1
        assert np.max(abs(bounds(cd.SurfaceBodies.Item(1)) - before_bounds)) < 1e-5
        assert all(s.Consumed and not s.Visible for s in cd.Sketches)
        report["added_material_mm3"] = body_difference(cd.SurfaceBodies.Item(1), before)
        report["removed_material_mm3"] = body_difference(before, cd.SurfaceBodies.Item(1))
        # Verify fitted hardware before accepting the transaction.
        contacts = []
        for o in rear.ComponentDefinition.Occurrences.AllLeafOccurrences():
            path = Path(o.Definition.Document.FullFileName)
            if path.name == d.DisplayName or path == Path(d.FullFileName):
                continue
            for b in o.Definition.SurfaceBodies:
                if not b.IsSolid:
                    continue
                cp = app.TransientBRep.Copy(b)
                app.TransientBRep.Transform(cp, o.Transformation)
                pb = bounds(cp)
                if np.any(
                    np.minimum(pb[1], before_bounds[1]) - np.maximum(pb[0], before_bounds[0]) < 1e-4
                ):
                    continue
                common = app.TransientBRep.Copy(cd.SurfaceBodies.Item(1))
                app.TransientBRep.DoBoolean(common, cp, C.kBooleanTypeIntersect)
                volume = common.Volume(0.0001) * 1000 if common.Faces.Count else 0
                if volume > 1e-5:
                    contacts.append(
                        {
                            "component": o.Name,
                            "file": path.relative_to(R).as_posix(),
                            "volume_mm3": volume,
                        }
                    )
        report["rear_hardware_contacts"] = contacts
        assert not contacts, contacts
        assert sha(R / report["donor"]) == report["donor_sha256"]
        transaction.End()
        transaction = None
        save_only(d)
        report["panel_sha256"] = sha(R / report["panel"])
        report["native_volume_mm3"] = cd.SurfaceBodies.Item(1).Volume(0.0001) * 1000
        mirror = StepMirror(R)
        _attach_references(mirror, R)
        context = mirror.reference_context()
        report["exports"] = []
        for relative in [
            report["panel"],
            "ElectronicsBox/esp32-current-logger/Hall-inward-rear-module.iam",
            "ElectronicsBox/esp32-current-logger/Hall-current-simple-oled.iam",
            "ElectronicsBox/esp32-current-logger/Hall-current-inward-trial.iam",
        ]:
            path = R / relative
            assert mirror.blocker(relative, context) is None
            temp = scratch / ("bridge-export-" + path.name)
            shutil.copy2(path, temp)
            inspection = app.Documents.Open(str(temp), False)
            health(inspection)
            target = mirror.target(relative)
            target.parent.mkdir(parents=True, exist_ok=True)
            started = time.perf_counter()
            inspection.SaveAs(str(target), True)
            mirror._record(
                relative,
                path.stat(),
                ExportResult(path, target, "exported", time.perf_counter() - started),
            )
            inspection.ReleaseReference()
            inspection.Close(True)
            inspection = None
            report["exports"].append(
                {"file": relative, "native_sha256": sha(path), "step_sha256": sha(target)}
            )
            print("EXPORTED", relative, flush=True)
        status = mirror.status(scan_workspace(R, include_vendor=False, hash_files=False))
        assert not mirror.needs_doctor(status)
        report["Doctor"] = {
            "current": len(status.current),
            "stale": len(status.stale),
            "missing": len(status.missing),
            "blockers": [],
        }
    finally:
        if transaction is not None:
            transaction.Abort()
        if inspection is not None:
            try:
                inspection.ReleaseReference()
                inspection.Close(True)
            except Exception:
                pass
        for suffix in [".iam", ".ipt"]:
            for path in [
                d.FullFileName
                for d in app.Documents
                if d.FullFileName not in initial
                and d.Views.Count == 0
                and d.FullFileName.endswith(suffix)
            ]:
                try:
                    acquired = next(d for d in app.Documents if d.FullFileName == path)
                    acquired.ReleaseReference()
                    acquired.Close(True)
                except Exception:
                    pass
        app.SilentOperation = silent
        report["remaining_task_background"] = [
            d.FullFileName
            for d in app.Documents
            if d.FullFileName not in initial and d.Views.Count == 0
        ]
        (scratch / "copied-bridge-check.json").write_text(json.dumps(report, indent=2) + "\n")
        if report.get("Doctor"):
            (O / "hall-tested-bridge-steps-check.json").write_text(
                json.dumps(report, indent=2) + "\n"
            )


if __name__ == "__main__":
    main()
