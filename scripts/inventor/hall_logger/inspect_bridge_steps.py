"""Read native feature/sketch and face stations for the owner's FDM bridge seats."""


def main():
    import argparse
    import json
    from pathlib import Path

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scratch", type=Path, required=True)
    args = parser.parse_args()
    scratch = args.scratch.resolve()
    assert not scratch.is_relative_to(Path.cwd().resolve())
    scratch.mkdir(parents=True, exist_ok=True)

    from hall_panel_ops import C, R, app, bounds, doc, health, sha  # noqa: E402

    initial = {
        d.FullFileName: {"dirty": bool(d.Dirty), "views": d.Views.Count} for d in app.Documents
    }
    silent = app.SilentOperation
    app.SilentOperation = True
    result = {"initial_documents": initial, "parts": []}
    try:
        assert Path(app.DesignProjectManager.ActiveDesignProject.FullFileName) == R / "PIHTI.ipj"
        for relative in [
            "ElectronicsBox/TempController-v2/tc-back-panel-150W.ipt",
            "ElectronicsBox/esp32-current-logger/LK-Hall-inward-rear-panel.ipt",
            "ElectronicsBox/modular-sensor-box/sensor-box-back-panel.ipt",
        ]:
            d = doc(R / relative)
            health(d)
            cd = d.ComponentDefinition
            record = {
                "file": relative,
                "sha256": sha(R / relative),
                "body_bounds_mm": [bounds(b).tolist() for b in cd.SurfaceBodies],
                "features": [],
                "planes": [],
                "parameters": [],
            }
            for parameter in cd.Parameters:
                try:
                    record["parameters"].append([parameter.Name, parameter.Expression])
                except Exception:
                    pass
            for feature in cd.Features:
                item = {"name": feature.Name, "health": int(feature.HealthStatus)}
                try:
                    item["kind"] = feature._comobj.GetTypeInfo(0).GetDocumentation(-1)[0]
                except Exception:
                    pass
                try:
                    item["range_mm"] = [
                        [getattr(p, k) * 10 for k in ["X", "Y", "Z"]]
                        for p in [feature.RangeBox.MinPoint, feature.RangeBox.MaxPoint]
                    ]
                except Exception:
                    pass
                try:
                    definition = feature.Definition
                    item["depth_mm"] = definition.Extent.Distance.Value * 10
                    item["direction"] = int(definition.Extent.Direction)
                    sk = definition.Profile.Parent
                    item["sketch"] = sk.Name
                    item["sketch_points_mm"] = [
                        [getattr(q, k) * 10 for k in ["X", "Y", "Z"]]
                        for p in sk.SketchPoints
                        for q in [sk.SketchToModelSpace(p.Geometry)]
                    ]
                except Exception:
                    pass
                record["features"].append(item)
            for bi, body in enumerate(cd.SurfaceBodies, 1):
                for fi, face in enumerate(body.Faces, 1):
                    try:
                        g = face.Geometry
                        if face.SurfaceType == C.kPlaneSurface:
                            record["planes"].append(
                                {
                                    "body": bi,
                                    "face": fi,
                                    "normal": [g.Normal.X, g.Normal.Y, g.Normal.Z],
                                    "point_mm": [
                                        g.RootPoint.X * 10,
                                        g.RootPoint.Y * 10,
                                        g.RootPoint.Z * 10,
                                    ],
                                    "area_mm2": face.Evaluator.Area * 100,
                                    "bounds_mm": [
                                        [getattr(p, k) * 10 for k in ["X", "Y", "Z"]]
                                        for p in [
                                            face.Evaluator.RangeBox.MinPoint,
                                            face.Evaluator.RangeBox.MaxPoint,
                                        ]
                                    ],
                                }
                            )
                    except Exception:
                        pass
            result["parts"].append(record)
            print(
                relative, [(f["name"], f.get("depth_mm")) for f in record["features"]], flush=True
            )
    finally:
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
        result["remaining_task_background"] = [
            d.FullFileName
            for d in app.Documents
            if d.FullFileName not in initial and d.Views.Count == 0
        ]
        (scratch / "bridge-feature-inspection.json").write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
