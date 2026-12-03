"""Tessellate and compare Hall bridge layers with the actual donor seat.

This is offline geometry verification. It writes only to --scratch and does
not open Inventor, a slicer GUI or any desktop surface.
"""


def main():
    import argparse
    import hashlib
    import json
    import math
    import subprocess
    from pathlib import Path

    import numpy as np
    import trimesh
    from OCP.BRepMesh import BRepMesh_IncrementalMesh
    from OCP.STEPControl import STEPControl_Reader
    from OCP.StlAPI import StlAPI_Writer
    from PIL import Image, ImageDraw, ImageFont
    from shapely.geometry import Polygon, box

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scratch", type=Path, required=True)
    args = parser.parse_args()
    R = Path.cwd()
    S = args.scratch.resolve()
    assert not S.is_relative_to(R.resolve())
    report = json.loads((S / "copied-bridge-check.json").read_text())

    def sha(p):
        return hashlib.sha256(p.read_bytes()).hexdigest()

    native = R / report["panel"]
    assert sha(native) == report["panel_sha256"]
    step = R.parent / (R.name + "-step") / (report["panel"] + ".step")
    assert sha(step) == report["exports"][0]["step_sha256"]

    def mesh_step(path, label):
        reader = STEPControl_Reader()
        assert int(reader.ReadFile(str(path))) == 1
        reader.TransferRoots()
        shape = reader.OneShape()
        BRepMesh_IncrementalMesh(shape, 0.015, False, math.radians(3), True).Perform()
        writer = StlAPI_Writer()
        writer.ASCIIMode = False
        target = S / (label + ".stl")
        assert writer.Write(shape, str(target))
        return trimesh.load_mesh(target, process=True)

    T = np.array([[1, 0, 0, 0], [0, 0, 1, 2.5], [0, -1, 0, 3], [0, 0, 0, 1]], dtype=float)
    mesh = mesh_step(step, "bridge-rear-native")
    mesh.apply_transform(T)
    mesh.merge_vertices(digits_vertex=5)
    assert mesh.is_watertight and mesh.is_winding_consistent and mesh.volume > 0
    assert abs(mesh.bounds[0, 2]) < 1e-5
    assert abs(mesh.volume - report["native_volume_mm3"]) / report["native_volume_mm3"] < 0.001
    candidate = S / "hall65-rear-panel-candidate.stl"
    mesh.export(candidate)
    donor = mesh_step(S / "donor-xt60-seat.step", "donor-seat-native")
    M = np.array(report["donor_to_Hall_matrix_cm"])
    M[:3, 3] *= 10
    donor.apply_transform(T @ M)
    roi = box(
        donor.bounds[0, 0] + 0.02,
        donor.bounds[0, 1] + 0.02,
        donor.bounds[1, 0] - 0.02,
        donor.bounds[1, 1] - 0.02,
    )
    old_path = S / "failed-rear.stl"
    old_path.write_bytes(
        subprocess.check_output(
            ["git", "show", "fc72050:stl/hall-current-logger-65mm/hall65-rear-panel.stl"]
        )
    )
    old = trimesh.load_mesh(old_path, process=True)

    def section(m, z):
        lines = m.section(plane_origin=[0, 0, z], plane_normal=[0, 0, 1])
        result = Polygon()
        assert lines is not None
        for path in lines.discrete:
            if len(path) > 3:
                poly = Polygon(path[:, :2]).buffer(0)
                result = result.symmetric_difference(poly)
        return result.intersection(roi)

    levels = [0.15, 0.45, 0.9, 0.99, 1.01, 1.2, 1.29, 1.31, 1.5, 1.59, 1.61, 1.8, 2.1, 2.7]
    checks = []
    for z in levels:
        expected = section(donor, z)
        actual = section(mesh, z)
        failed = section(old, z)
        error = expected.symmetric_difference(actual).area
        assert error < 0.10, (z, error)
        checks.append(
            {
                "print_height_mm": z,
                "copied_vs_donor_symmetric_area_mm2": error,
                "failed_flat_floor_vs_donor_area_mm2": failed.symmetric_difference(expected).area,
                "expected_material_area_mm2": expected.area,
            }
        )
    result = {
        "candidate_sha256": sha(candidate),
        "native_sha256": sha(native),
        "source_STEP_sha256": sha(step),
        "donor_sha256": report["donor_sha256"],
        "print_transform_mm": T.tolist(),
        "watertight": True,
        "consistent_winding": True,
        "dimensions_mm": mesh.extents.tolist(),
        "volume_mm3": float(mesh.volume),
        "absolute_deflection_mm": 0.015,
        "angular_deflection_degrees": 3,
        "layer_comparison": checks,
        "maximum_donor_area_difference_mm2": max(
            x["copied_vs_donor_symmetric_area_mm2"] for x in checks
        ),
        "layer_height_for_slicer_mm": 0.3,
        "nozzle_diameter_for_slicer_mm": 0.6,
    }
    (S / "bridge-layer-verification.json").write_text(json.dumps(result, indent=2) + "\n")

    # A compact section drawing makes the two bridge stages reviewable.
    view_levels = [0.9, 1.2, 1.5, 1.8]
    canvas = Image.new("RGB", (1800, 650), (244, 246, 249))
    draw = ImageDraw.Draw(canvas)
    font = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 22)
    small = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 17)
    x0, y0, x1, y1 = roi.bounds
    scale = min(390 / (x1 - x0), 450 / (y1 - y0))
    for i, z in enumerate(view_levels):
        shape = section(mesh, z)
        origin = (i * 450 + 25, 90)
        draw.text((i * 450 + 22, 18), f"Print height {z:.1f} mm", font=font, fill=(25, 35, 45))
        polys = list(shape.geoms) if hasattr(shape, "geoms") else [shape]
        for p in polys:
            outer = [
                (origin[0] + (x - x0) * scale, origin[1] + (y1 - y) * scale)
                for x, y in p.exterior.coords
            ]
            draw.polygon(outer, fill=(100, 130, 155))
            for ring in p.interiors:
                draw.polygon(
                    [
                        (origin[0] + (x - x0) * scale, origin[1] + (y1 - y) * scale)
                        for x, y in ring.coords
                    ],
                    fill=(244, 246, 249),
                )
        draw.text(
            (i * 450 + 22, 550),
            [
                "Open flange recess",
                "First bridge stage",
                "Second bridge stage",
                "Supported final openings",
            ][i],
            font=small,
            fill=(25, 35, 45),
        )
    draw.text(
        (22, 605),
        "Exact donor profiles; 0.3 mm layer / 0.6 mm nozzle check. Blue is material, white is open.",
        font=small,
        fill=(25, 35, 45),
    )
    canvas.save(S / "bridge-layer-stages.png")

    # Isolate the connector region to locate full-model slicer warnings. The
    # existing horizontal corner-return holes are deliberately outside this coupon.
    from OCP.BRepAlgoAPI import BRepAlgoAPI_Common
    from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform
    from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox
    from OCP.gp import gp_Pnt, gp_Trsf

    reader = STEPControl_Reader()
    assert int(reader.ReadFile(str(step))) == 1
    reader.TransferRoots()
    tr = gp_Trsf()
    tr.SetValues(*T[:3].reshape(-1).tolist())
    shape = BRepBuilderAPI_Transform(reader.OneShape(), tr, True).Shape()
    crop = BRepPrimAPI_MakeBox(gp_Pnt(-23, -31, 0), gp_Pnt(23, -4, 8)).Shape()
    coupon = BRepAlgoAPI_Common(shape, crop).Shape()
    BRepMesh_IncrementalMesh(coupon, 0.015, False, math.radians(3), True).Perform()
    writer = StlAPI_Writer()
    writer.ASCIIMode = False
    assert writer.Write(coupon, str(S / "bridge-seat-coupon.stl"))
    coupon_mesh = trimesh.load_mesh(S / "bridge-seat-coupon.stl", process=True)
    assert coupon_mesh.is_watertight and coupon_mesh.is_winding_consistent
    print(
        "DONOR LAYERS MATCH",
        result["maximum_donor_area_difference_mm2"],
        "mm2;",
        len(mesh.faces),
        "triangles",
        flush=True,
    )


if __name__ == "__main__":
    main()
