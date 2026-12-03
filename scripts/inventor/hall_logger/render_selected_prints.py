"""Render the selected print files from their verified STL meshes, offline."""

import argparse
import hashlib
import json
from pathlib import Path

import trimesh
from PIL import Image, ImageDraw, ImageFont

from pihti_dedup.mesh_render import Style, render_triangles


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--kit", type=Path, default=Path("stl/hall-current-logger-65mm"))
    args = parser.parse_args()
    kit = args.kit.resolve()
    manifest = json.loads((kit / "export-manifest.json").read_text())
    records = {x["file"]: x for x in manifest["files"]}
    names = [
        "hall65-front-panel.stl",
        "hall65-rear-panel.stl",
        "hall65-original-oled-insert.stl",
        "hall65-original-oled-surround.stl",
    ]
    canvas = Image.new("RGB", (1400, 1500), (244, 246, 249))
    draw = ImageDraw.Draw(canvas)
    try:
        font = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 22)
    except OSError:
        font = ImageFont.load_default(size=22)
    rear_mesh = None
    style = Style(background=(244, 246, 249), base_color=(148, 158, 170))
    for i, name in enumerate(names):
        path = kit / name
        assert hashlib.sha256(path.read_bytes()).hexdigest() == records[name]["stl_sha256"]
        mesh = trimesh.load_mesh(path, process=True)
        assert mesh.is_watertight and mesh.is_winding_consistent and mesh.volume > 0
        view = render_triangles(
            mesh.triangles, size=700, ssaa=1, style=style, eye_dir=(1, -1.5, 1.5)
        )
        x, y = (i % 2) * 700, (i // 2) * 750
        canvas.paste(view, (x, y + 40))
        draw.text((x + 12, y + 10), name, font=font, fill=(30, 42, 57))
        if name == "hall65-rear-panel.stl":
            rear_mesh = mesh
    canvas.save(kit / "print-orientations.png")
    assert rear_mesh is not None
    output = Path(
        "ElectronicsBox/esp32-current-logger/review-views/hall-open-top-xt60-rear.png"
    )
    render_triangles(
        rear_mesh.triangles, size=1200, ssaa=1, style=style, eye_dir=(1, -1.5, 1.5)
    ).save(output)
    print("Selected print views refreshed from current mesh hashes.")


if __name__ == "__main__":
    main()
