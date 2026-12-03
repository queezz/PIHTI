"""Plot the actual old/new headless-slicer paths through the XT60 bridge stages.

G-code is verification output only, not printer-ready fabrication output.
"""


def main():
    import argparse
    import json
    import re
    from collections import Counter
    from pathlib import Path

    import numpy as np
    import trimesh
    from PIL import Image, ImageDraw, ImageFont
    from shapely.geometry import LineString, Polygon, box

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scratch", type=Path, required=True)
    args = parser.parse_args()
    S = args.scratch.resolve()
    assert not S.is_relative_to(Path.cwd().resolve())
    roi = box(-20, -27, 20, -7)
    levels = [1.2, 1.5, 1.8]

    def paths(file):
        position = {"X": 0.0, "Y": 0.0, "Z": 0.0, "E": 0.0}
        absolute_e = True
        kind = "unspecified"
        result = []
        path_id = 0
        for line in file.read_text().splitlines():
            if line.startswith(";TYPE:"):
                kind = line[6:].strip()
            command = line.split(";", 1)[0].strip()
            if command == "M82":
                absolute_e = True
            if command == "M83":
                absolute_e = False
            fields = {k: float(v) for k, v in re.findall(r"([XYZE])(-?\d+(?:\.\d+)?)", command)}
            if command.startswith("G92"):
                position.update(fields)
                continue
            if not (command.startswith("G0 ") or command.startswith("G1 ")):
                continue
            previous = dict(position)
            for k, v in fields.items():
                position[k] = position[k] + v if k == "E" and not absolute_e else v
            if position["E"] <= previous["E"] + 1e-7 or not any(k in fields for k in ["X", "Y"]):
                if any(k in fields for k in ["X", "Y"]):
                    path_id += 1
                continue
            if not any(abs(position["Z"] - z) < 1e-4 for z in levels):
                continue
            start = [previous["X"] - 100, previous["Y"] - 100]
            end = [position["X"] - 100, position["Y"] - 100]
            if start == end:
                continue
            clipped = LineString([start, end]).intersection(roi)
            pieces = list(clipped.geoms) if hasattr(clipped, "geoms") else [clipped]
            for p in pieces:
                if p.geom_type == "LineString" and p.length > 0.001:
                    result.append(
                        {
                            "height_mm": position["Z"],
                            "kind": kind,
                            "path_id": path_id,
                            "xy": list(p.coords),
                            "length_mm": p.length,
                        }
                    )
        return result

    old = paths(S / "failed-check.gcode")
    new = paths(S / "corrected-check.gcode")
    canvas = Image.new("RGB", (1800, 900), (244, 246, 249))
    draw = ImageDraw.Draw(canvas)
    font = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 23)
    small = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 17)
    summary = []
    for row, (label, data) in enumerate([("Failed flat seat", old), ("Copied donor steps", new)]):
        for col, z in enumerate(levels):
            ox = col * 600 + 30
            oy = row * 420 + 65
            selected = [p for p in data if abs(p["height_mm"] - z) < 1e-4]
            draw.text((ox, oy - 45), f"{label}: Z {z:.1f} mm", font=font, fill=(25, 35, 45))
            for p in selected:
                bridge = "bridge" in p["kind"].lower()
                perimeter = "perimeter" in p["kind"].lower()
                color = (
                    (24, 144, 86) if bridge else ((182, 63, 53) if perimeter else (76, 107, 155))
                )
                coords = [(ox + (x + 20) * 13, oy + (-7 - y) * 13) for x, y in p["xy"]]
                draw.line(coords, fill=color, width=2)
            counts = dict(Counter(p["kind"] for p in selected))
            summary.append({"version": label, "height_mm": z, "extrusion_segment_counts": counts})
    draw.text(
        (30, 855),
        "Green: bridge infill. Red: perimeters. Blue: other fill. 0.3 mm layers, 0.6 mm nozzle; headless verification only.",
        font=small,
        fill=(25, 35, 45),
    )
    canvas.save(S / "bridge-toolpath-comparison.png")
    report = {
        "slicer": "PrusaSlicer 2.9.4 console",
        "profile": "Isolated verification profile; not a reproduction of every Orca setting",
        "layer_height_mm": 0.3,
        "first_layer_mm": 0.3,
        "nozzle_mm": 0.6,
        "perimeters": 4,
        "bridge_speed_mm_s": 25,
        "bridge_flow_ratio": 0.95,
        "support_generation": False,
        "summary": summary,
        "slicer_warning": "Floating bridge anchors; reported for both full models and the corrected coupon. Not treated as a clean slicer pass.",
        "purpose": "Review actual stage paths together with exact donor section comparisons; no G-code is published for printing.",
    }

    def previous_material(mesh, z):
        # Prusa slices each nominal layer at its midpoint; the previous layer's
        # midpoint is therefore z - 0.3 - 0.15 for these 0.3 mm layers.
        section = mesh.section(plane_origin=[0, 0, z - 0.45], plane_normal=[0, 0, 1])
        shape = Polygon()
        for points in section.discrete:
            if len(points) > 3:
                shape = shape.symmetric_difference(Polygon(points[:, :2]).buffer(0))
        return shape

    anchor_checks = []
    for label, data, filename in [
        ("old", old, "failed-rear.stl"),
        ("new", new, "hall65-rear-panel-candidate.stl"),
    ]:
        mesh = trimesh.load_mesh(S / filename, process=True)
        for z in levels:
            material = previous_material(mesh, z).buffer(0.34)
            groups = {}
            for p in data:
                if abs(p["height_mm"] - z) < 1e-4 and "perimeter" in p["kind"].lower():
                    groups.setdefault(p["path_id"], []).append(p)
            loops = []
            for key, segments in groups.items():
                coords = [segments[0]["xy"][0]] + [p["xy"][-1] for p in segments]
                if np.linalg.norm(np.array(coords[0]) - np.array(coords[-1])) > 0.68:
                    continue
                line = LineString(coords)
                supported = line.intersection(material).length
                loops.append(
                    {
                        "path": key,
                        "kind": segments[0]["kind"],
                        "length_mm": line.length,
                        "touches_previous_material_mm": supported,
                        "fully_unsupported": supported < 0.01,
                    }
                )
            anchor_checks.append(
                {
                    "version": label,
                    "height_mm": z,
                    "closed_perimeter_paths": loops,
                    "fully_unsupported_count": sum(p["fully_unsupported"] for p in loops),
                }
            )
    old_first = next(x for x in anchor_checks if x["version"] == "old" and x["height_mm"] == 1.2)
    new_first = next(x for x in anchor_checks if x["version"] == "new" and x["height_mm"] == 1.2)
    print(
        "Closed paths checked",
        [
            (
                x["version"],
                x["height_mm"],
                len(x["closed_perimeter_paths"]),
                x["fully_unsupported_count"],
            )
            for x in anchor_checks
        ],
        flush=True,
    )
    assert old_first["fully_unsupported_count"] > 0
    assert new_first["fully_unsupported_count"] == 0, new_first
    report["closed_perimeter_anchor_checks"] = anchor_checks
    report["anchor_check_scope"] = (
        "Checks whether each closed path touches previous-layer material within half the 0.68 mm nominal line width; not a strength or sag prediction."
    )
    (S / "bridge-toolpath-review.json").write_text(json.dumps(report, indent=2) + "\n")
    print(
        "First bridge layer unsupported closed perimeter paths:",
        old_first["fully_unsupported_count"],
        "before;",
        new_first["fully_unsupported_count"],
        "after",
        flush=True,
    )


if __name__ == "__main__":
    main()
