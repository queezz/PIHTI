"""Measure actual source bridge operations and connector pose; scratch only."""


def main():
    import argparse
    import json
    from pathlib import Path

    import numpy as np

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scratch", type=Path, required=True)
    args = parser.parse_args()
    scratch = args.scratch.resolve()
    assert not scratch.is_relative_to(Path.cwd().resolve())
    scratch.mkdir(parents=True, exist_ok=True)
    from hall_panel_ops import (  # noqa: E402
        C,
        R,
        app,
        array,
        base_solid,
        bounds,
        doc,
        matrix,
        sha,
        tg,
    )

    initial = {d.FullFileName for d in app.Documents}
    silent = app.SilentOperation
    app.SilentOperation = True
    r = {}
    temp = None
    try:
        d = doc(R / "ElectronicsBox/TempController-v2/tc-back-panel-150W.ipt")
        before = sha(Path(d.FullFileName))
        r["source_sha256"] = before
        r["features"] = []
        for name in ["XT60", "Extrusion17", "Extrusion19", "Extrusion20"]:
            f = d.ComponentDefinition.Features.Item(name)
            de = f.Definition
            r["features"].append(
                {
                    "name": name,
                    "operation": int(de.Operation),
                    "join_enum": int(C.kJoinOperation),
                    "cut_enum": int(C.kCutOperation),
                }
            )
        a = doc(R / "ElectronicsBox/TempController-v2/TempController-v2.iam")
        panel = next(
            o
            for o in a.ComponentDefinition.Occurrences
            if Path(o.Definition.Document.FullFileName).name == "tc-back-panel-150W.ipt"
        )
        connector = next(
            o
            for o in a.ComponentDefinition.Occurrences
            if Path(o.Definition.Document.FullFileName).name == "Amass_XT60E-F.iam"
        )
        relative = np.linalg.inv(array(panel.Transformation)) @ array(connector.Transformation)
        r["connector_to_panel_cm"] = relative.tolist()
        for o in connector.SubOccurrences:
            if Path(o.Definition.Document.FullFileName).name.startswith("Case^"):
                case = app.TransientBRep.Copy(o.Definition.SurfaceBodies.Item(1))
                # This immediate sub-occurrence transform is in the top assembly.
                m = np.linalg.inv(array(panel.Transformation)) @ array(o.Transformation)
                app.TransientBRep.Transform(case, matrix(m))
                r["case_in_panel_bounds_mm"] = bounds(case).tolist()
        box = tg.CreateBox()
        box.MinPoint = tg.CreatePoint(-5.3, -1.6, 0)
        box.MaxPoint = tg.CreatePoint(-3.4, 2.2, 0.6)
        local = app.TransientBRep.Copy(d.ComponentDefinition.SurfaceBodies.Item(1))
        app.TransientBRep.DoBoolean(
            local, app.TransientBRep.CreateSolidBlock(box), C.kBooleanTypeIntersect
        )
        temp = app.Documents.Add(
            C.kPartDocumentObject, str(R / "PIHTI Templates/Standard.ipt"), False
        )
        base_solid(temp, local, "Exact tested XT60 bridge-seat section")
        temp.SaveAs(str(scratch / "donor-xt60-seat.step"), True)
        # Exercise a transient axial reflection, without changing a native file.
        cp = app.TransientBRep.Copy(local)
        m = matrix([[0, 1, 0, -0.295], [0, 0, -1, 0.5], [1, 0, 0, 2.425546278499245], [0, 0, 0, 1]])
        app.TransientBRep.Transform(cp, m)
        r["transformed_local_volume_mm3"] = cp.Volume(0.0001) * 1000
        r["original_local_volume_mm3"] = local.Volume(0.0001) * 1000
        r["reflection_bounds_mm"] = bounds(cp).tolist()
        assert abs(r["transformed_local_volume_mm3"] - r["original_local_volume_mm3"]) < 1e-4
        assert sha(Path(d.FullFileName)) == before
        print(json.dumps(r, indent=2), flush=True)
    finally:
        if temp is not None:
            try:
                temp.Close(True)
            except Exception:
                pass
        for suffix in [".iam", ".ipt"]:
            for p in [
                d.FullFileName
                for d in app.Documents
                if d.FullFileName not in initial
                and d.Views.Count == 0
                and d.FullFileName.endswith(suffix)
            ]:
                try:
                    acquired = next(d for d in app.Documents if d.FullFileName == p)
                    acquired.ReleaseReference()
                    acquired.Close(True)
                except Exception:
                    pass
        app.SilentOperation = silent
        (scratch / "bridge-source-measurement.json").write_text(json.dumps(r, indent=2) + "\n")


if __name__ == "__main__":
    main()
