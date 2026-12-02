# 65 mm Hall current logger print kit

The original complete print set for the selected 65 mm Hall current logger.
Use the [current panel kit](../hall-current-logger-oled-fronts/README.md)
for either front option and the compact XT60 nut-trap rear. Its integral simple
mount and socketed PCB stack supersede the older front instructions and short
OLED spacer set below. Replace `hall65-rear-panel.stl` with the new nut-trap
rear; use two M3 nuts and M3 × 10 screws.

For the PCB option, replace this kit's front, keys and four OLED spacers with
the new panel, bezel, taller captive caps and socket spacers. For the simple
OLED option, omit those front parts and print the single integral-mount front.
Keep the already printed sleeve and remaining parts. The files below retain
their original export snapshot.

Print **26 pieces from 13 STL files** for the selected
[65 mm inward Hall assembly](../../ElectronicsBox/esp32-current-logger/Hall-current-inward-trial.iam).
Coordinates are **millimetres**, centered in XY with the bed at Z = 0.
Each file already has its intended print orientation. Quantities are per box.

![Supplied print orientations](print-orientations.png)

| File | Qty | XYZ size, mm | Bed orientation |
| --- | ---: | --- | --- |
| [sleeve-with-grips.stl](hall65-sleeve-with-grips.stl) | 1 | 73.20 × 80.60 × 113.29 | Rear end down; keep both grip volumes with the sleeve for fuzzy skin. |
| [retainer.stl](hall65-retainer.stl) | 1 | 67.35 × 76.35 × 3.52 | Broad flat bearing face down. |
| [front-panel.stl](hall65-front-panel.stl) | 1 | 73.40 × 64.40 × 14.35 | Exterior face down, mounting ears upward. |
| [rear-panel.stl](hall65-rear-panel.stl) | 1 | 74.00 × 65.00 × 19.00 | Exterior face down, mounting ears upward. |
| [sensor-mounting-plate.stl](hall65-sensor-mounting-plate.stl) | 1 | 90.00 × 65.00 × 5.97 | Flat plate back down; tapered PCB bosses upward. |
| [electronics-shelf.stl](hall65-electronics-shelf.stl) | 1 | 90.00 × 65.00 × 9.00 | Flat plate back down; bosses upward. |
| [outer-frame.stl](hall65-outer-frame.stl) | 1 | 95.00 × 70.00 × 3.00 | Broad frame face down. |
| [outer-post-17p49mm.stl](hall65-outer-post-17p49mm.stl) | 4 | 7.00 × 13.00 × 17.49 | Flat axial end down; rod bore vertical. |
| [inner-post-29mm.stl](hall65-inner-post-29mm.stl) | 4 | 7.00 × 13.00 × 29.00 | Flat axial end down; rod bore vertical. |
| [pcb-spacer-3mm.stl](hall65-pcb-spacer-3mm.stl) | 4 | 7.00 × 7.00 × 3.00 | Flat end down. Source filename is historical; actual spacer height is 3 mm. |
| [key.stl](hall65-key.stl) | 3 | 12.00 × 12.00 × 3.00 | Closed finger face down, socket upward. |
| [oled-spacer-2p54mm.stl](hall65-oled-spacer-2p54mm.stl) | 2 | 4.60 × 4.60 × 2.54 | Flat annular end down; bore vertical. |
| [oled-spacer-2p52mm.stl](hall65-oled-spacer-2p52mm.stl) | 2 | 4.60 × 4.60 × 2.52 | Flat annular end down; bore vertical. |

## Sleeve and grip regions

The sleeve STL contains the case and its two separate grip volumes, in their
original relative positions. Each constituent solid is closed and consistently
wound. Their shared contact faces make a globally welded mesh nonmanifold;
preserve them as parts of one object for the existing grip/fuzzy-skin workflow.
The retainer is a separate print.

For explicit part names, use
[hall65-sleeve-with-grips.3mf](hall65-sleeve-with-grips.3mf) instead of the sleeve
STL. It contains `Sleeve case`, `Grip left` and `Grip right` as three closed
parts of one build object. No slicer profile or fuzzy-skin settings are embedded.
Print one sleeve from either container.

## Assembly and printing details

- The electronics shelf has the unused MAX sensor mounts removed. Its RTC
  mounting pattern is turned 180 degrees and relocated with the module; keep
  the modeled orientation. J1 LOGGER is the required Hall-head connector.
  The mated plug and an initial 4 mm wire exit clear the RTC and other parts.
- Solder the six-way XH header directly onto the SD board and clip the tails to
  about **1 mm beyond the PCB underside**. The header pitch is 2.50 mm versus
  2.54 mm on the SD board; centering the row needs about 0.10 mm adjustment at
  each end. Check the actual leads and soldered joint before tightening the board.
  The SD slot and USB access retain their existing positions.
- Fit the two 2.54 mm OLED spacers at the upper holes and two 2.52 mm spacers at
  the lower holes. The 3 mm PCB spacer comes from the historical
  `shaft-10mm.ipt` source; the exported height is measured, not inferred from its name.
- The four 29 mm and four 17.49 mm posts retain the owner's rounded rectangular
  section and panel screw pilots. The Hall plate replaces the redundant frame
  at its end; only the opposite outer frame is included.
- Panels print with the exterior down and ears up. Check the panel screw-hole
  bridges in the slicer with the chosen process. The sleeve prints rear end down;
  the retainer prints on its broad flat bearing face. The keys print closed face
  down with sockets up. Keep your established material and fit settings.

Native geometry checks and reserved connector spaces pass. The actual soldered
SD header, crimp plugs, complete wire bends, Hall current loop and new printed
parts still need a physical dry fit.

## Export evidence and reproduction

[export-manifest.json](export-manifest.json) records every native source, model
state, source and STEP hashes, selected bodies, quantities, native-to-print
matrix, STL hash, dimensions, volume comparison and bed contact area. It uses
the saved working sources from 2026-12-01. The electronics changes are documented
in the [design notes](../../ElectronicsBox/esp32-current-logger/README.md).

Re-export the named native files through the repository's STEP mirror after
Doctor and native health checks. For the two OLED model states, use the installed
solids from the full assembly mirror. Select the specified bodies without fusing
the grip regions, apply each manifest transform in millimetres, and tessellate
with Open Cascade BRepMesh: **0.025 mm absolute deflection, 5 degrees angular
deflection**. Write binary STL. Reload independently and verify the listed
bounds, volumes, closed constituent solids, winding and bed contact. No existing
coarse STL is used as a geometry source.

The unused MAX mounting sketch was subsequently deleted from the native shelf.
Native solid differences before/after are zero in both directions; all STL files
remain unchanged. The manifest records the cleaned shelf's new source/STEP hashes
and links the cleanup evidence.
