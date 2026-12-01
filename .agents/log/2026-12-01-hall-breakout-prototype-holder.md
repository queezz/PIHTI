# Breakout and Hall prototype holder

Made the requested simple open holder for the two boards in the owner's photo:
original July 2025 Rev 1 breakout and ordered Rev A Hall head. Reused the existing
colored native PCB models and the established ESP32/socket placement. No Rev 1.5
board substitution, board regeneration or original enclosure edit.

## Delivered

- `ElectronicsBox/esp32-current-logger/LK-Hall-breakout-prototype-holder.ipt`:
  95 × 130 × 3 mm plate, eight integral 6 mm standoffs, Ø6 mm seats, Ø12 mm
  45-degree roots, R5 corners and C0.4 top/bottom edge breaks. Straight Ø2.5 mm
  blind pilots leave a 1 mm closed floor. All four sketches are fully constrained,
  consumed and hidden; meaningful dimensions are named parameters.
- `Hall-breakout-prototype.iam`: both boards, socketed ESP32 and eight M3 × 8
  screws. Boards use healthy origin-plane constraints; static hardware is fixed.
- `stl/hall-breakout-prototype/`: one oriented binary STL, print/hardware notes,
  independent mesh manifest and print preview. Colored assembled/top views and
  native fit evidence live beside the native assembly.

## Source review and design

Read the owning board repo and measured the archived physical models. Breakout
mounting axes are 77 × 53 mm in holder XY; Hall axes are 57 × 39 mm. About 13 mm
between board outlines leaves open top access to XH plugs and jumpers. The PCB
laminate origins sit at 9.035 mm to accommodate bottom copper at the 9 mm seats.
The archived breakout does not model that bottom copper separately; the small
laminate gap is intentional. Hardware bearing planes include top-copper height.

Inspected the owner's double base plate and print-tested red shelf, and measured
the existing Hall plate's tapered-root feature before reproducing that pattern.
The board and source-part hashes are in `prototype-holder-check.json`. Read-only
duplicate inventory: 431 files, four hash groups (three renamed), one same-name/
same-size and two same-name/different-size groups; no source cleanup or moves.

## Verification and ownership

Native feature, relationship and reference checks pass. All eight mounting axes
coincide with the measured board holes to numerical precision. Changed physical
solid checks find only the eight intended screw/plastic thread engagements;
no holder, board or hardware obstruction. Lowest electronic pin is 2 mm above
the flat base. Screw tips clear the blind-pilot floor by 1.58 mm.

Both new native STEP mirrors are current. Doctor after export: 1135 natives,
988 current, 146 pre-existing stale, one pre-existing missing, zero blockers.
Unrelated baseline paths are recorded by the preceding sketch cleanup evidence.
No attempt to resave the owner's many existing modified electronics files.

STL: 17,660 triangles, watertight, consistent winding, positive volume, correct
95 × 130 × 9 mm bounds and 12,152.45 mm² bed contact. Mesh/native volume differs
by 0.00456%. Tessellation uses saved solid STEP, absolute 0.025 mm/5 degrees.
Visually inspected the assembled model, top view and print-oriented holder.

All original sources were read only. No live screen/browser input or inspection.
Trial geometry and previews stayed outside Dropbox until verified. Failed early
construction attempts closed their unsaved task documents; final profiles were
explicitly solved before reading ConstraintStatus. Task-created assemblies,
parts and export inspection copies were released/closed parents first; final
task-acquired background-document checks reported none remaining. Existing
owner documents and unsaved edits were preserved.

Whitespace and strict documentation build pass. Notes check retains its two
existing missing-summary findings in BoronProbe_2026 and Plasma Vessel_2026.
Next hardware step: print one and dry-fit the real boards/pilots before tightening.
