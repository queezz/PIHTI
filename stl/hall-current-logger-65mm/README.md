# 65 mm Hall logger — selected print files

This is the single current print folder for the 65 mm Hall current logger.
The selected front uses the owner's original, already printed OLED insert.
The rear uses the Temperature Controller's short M3 × 8 countersunk screws.
Older logger print folders were removed at the owner's request on 2026-12-03.

## Print these two panels now

| File | Qty | Description |
| --- | ---: | --- |
| [hall65-front-panel.stl](hall65-front-panel.stl) | 1 | Matching front for the exact original OLED insert and surround |
| [hall65-rear-panel.stl](hall65-rear-panel.stl) | 1 | XT60 rear with open-top M3 nut seats; no unsupported pocket roofs |

**Reload both files in the slicer** if the older panels are already loaded.
The filenames were reused deliberately. Units are millimetres, with the exterior
faces down at Z = 0 and the mounting ears upward. Keep your established material
and fit settings. The already printed sleeve does not need replacing.

![Selected panels and original OLED parts](print-orientations.png)

The front's aperture, shoulder pockets and friction seat match the owner's
original insert. Fasten the OLED to that insert with the original four M2 × 4
screws, fit its original surround, then install it in the panel as before.
There is no front carrier PCB, socket extension, added bezel or button set in
this selected build. The original OLED pins retain their full length.

For the XT60, drop **two ordinary M3 nuts** into the open hex seats from inside.
The hex walls stop rotation while the two **M3 × 8 countersunk screws** tighten
from outside. These are the exact fastener type and positions used by
`TempController-v2.iam`; countersunk screw length includes the head.
The holders project only **3.2 mm inside** the panel. The pockets are 6.0 mm
across flats for the modeled 5.5 mm nuts, giving 0.25 mm clearance at each flat.
They are 2.6 mm deep for 2.4 mm-thick nuts. There are no roof bridges or inserts.

The XT60 flange recess now includes the owner's actual **0.6 mm and 0.3 mm bridge
stages** from the Temperature Controller. Reload the rear STL: the former flat
closure failed a print. The [CAD/FDM guide](../../docs/contributor/cad-fdm.md)
shows the source features and section/toolpath comparisons.

The owner deferred the actual Orca and physical trial for later. Physical test
printing is final operator validation after agentic CAD and digital checks.
Its result can provide an additional data point for a later revision. The
auxiliary Prusa diagnostic retains a bridge-anchor warning; this file is not
presented as physically print-validated.

![Open nut seats, viewed from inside](../../ElectronicsBox/esp32-current-logger/review-views/hall-open-top-xt60-rear.png)

## Original OLED parts, only if another copy is needed

| File | Qty | Source |
| --- | ---: | --- |
| [hall65-original-oled-insert.stl](hall65-original-oled-insert.stl) | 1 | Exact existing `oled-screen-mount.ipt` |
| [hall65-original-oled-surround.stl](hall65-original-oled-surround.stl) | 1 | Exact existing `sensor-box-oled-sleeve-trial.ipt` |

Reuse the ones already printed. Their native files and mesh geometry were not
redesigned. The panel was restored around their existing interface.

## Remaining unchanged case parts

| File | Qty |
| --- | ---: |
| [hall65-sleeve-with-grips.stl](hall65-sleeve-with-grips.stl) | 1 |
| [hall65-retainer.stl](hall65-retainer.stl) | 1 |
| [hall65-sensor-mounting-plate.stl](hall65-sensor-mounting-plate.stl) | 1 |
| [hall65-electronics-shelf.stl](hall65-electronics-shelf.stl) | 1 |
| [hall65-outer-frame.stl](hall65-outer-frame.stl) | 1 |
| [hall65-outer-post-17p49mm.stl](hall65-outer-post-17p49mm.stl) | 4 |
| [hall65-inner-post-29mm.stl](hall65-inner-post-29mm.stl) | 4 |
| [hall65-pcb-spacer-3mm.stl](hall65-pcb-spacer-3mm.stl) | 4 |

These files retain their original exports. In total the selected set contains
21 printed pieces from 12 STL files. Do not reprint parts already made.

The sleeve has three separate closed solids, preserving the case and two grip
regions for the established fuzzy-skin workflow. Use
[hall65-sleeve-with-grips.3mf](hall65-sleeve-with-grips.3mf) for explicit part names;
it contains no slicer profile. Do not print both the STL and 3MF sleeve.

## Native assembly and evidence

Open [Hall-current-simple-oled.iam](../../ElectronicsBox/esp32-current-logger/Hall-current-simple-oled.iam)
for this selected build. The newer PCB-front designs remain native alternatives;
they are not included in the current print folder. The separate breakout
prototype holder is a different object and keeps its own print folder.

[export-manifest.json](export-manifest.json) records quantities, source and mesh
hashes, dimensions and print transforms. Common parts retain their export-time
source hashes; the manifest also records their present source hashes. The new
front has zero native solid difference from its original-insert revision. The
rear uses fine 0.025 mm / 5 degree tessellation. Both panels reload closed and
consistently wound. Native fit checks include both complete boxes and the nut
drop-in path. Actual printed fit and hardware tolerances still need a dry fit.

The [CAD script collection](../../scripts/inventor/hall_logger/README.md) preserves
the automation and its inspection notes.
