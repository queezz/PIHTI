# Model the h-BN target mount (e) in Inventor

**FAILURE — strap screw heads clip the east end of the scan.** In the
modelled strap pose the two east strap-screw heads (rows z = ±5.5) leave
the beam clean only to u 6.2 with a domed ISO 7380 head, or u 5.05 with the
pihti-cad `M3x6-BHCS` head; the scan runs to u 6.5. At z = 0 the beam is
clean to u 6.55. The sketch sheets claimed 6.75 at the head rows, for a
strap lying on its inner edge (tilt 1.83°); in the assembly the strap rests
on the slab corner and the block shoulder (tilt 2.32°, inner edge 0.08
higher). Consequence: the scan points at u > 6.2 and |z| ≈ 4–7 would hit
or graze the east heads. **Next:** Kuzmin decides the fix. The drawings
still show strap t1.5. Recommended: strap t1.0, clean to u 8.05 (domed
head) / 6.9 (pihti-cad head) at the head rows and 8.4 at z = 0. Strap
t1.0 with the screws moved to u 20 gives 8.4 / 8.05. Other options checked
(screws at u 20 only, shoulder step −0.8, M2.5 heads) do not clear 6.5 with
the pihti-cad head.

**Pending — bore.** The real narrowest opening (reducer, gasket, cross arm)
is not measured. The mount envelope is r 15.75 about the port axis, set by
an east strap-screw head: 2.25 per side in the CAD cross bore Ø36, 3.75 in
the Ø39 adapter bore.

**Pending — open values kept as drawn:** pocket depth 2.5; stud M4 × 30
(× 35 open); slab 30 × 18.

## Check for Kuzmin

| Check | View | Datum | Result |
| --- | --- | --- | --- |
| Strap t1.5 or t1.0 | sheet 01, section A-A (strap 05 heads) and sheet 05 | strap face on the block shoulder | |
| Narrowest bore, reducer → gasket → cross arm | sheet 01, section A-A | port axis | Ø |
| ISO 7380 M3 head of the screws received: dk, k | — | head seat | dk  / k |

## Goal

Model the removable h-BN target mount (e) from the 9–10 December sketch
sheets as native Inventor parts, an assembly, a fit check in the ICF70
diagnostic cross and JIS A4 shop drawings, so the owner and students reuse
real models and the STEP mirror.

## Decisions

- Numbered parts are the made or machined ones, number = sheet: 02 blank
  (bought, pocket only), 03 pipe, 04 angle block, 05 strap ×2, 06
  retainer. Bought parts are named on sheet 01 and in its parts table.
- New shared parts: `ContentCenter/NW/NW40-blank.ipt` (ISO 2861 NW40
  blank in the form of `NW25-blank.ipt`), `ContentCenter/Fastners/M4x30-threaded-stud.ipt`
  and `M4-thin-nut.ipt` (saved from `M4-nut.ipt` with H 2.2; the original
  is unchanged). The strap and retainer screws reuse `M3x6-BHCS.ipt`.
- The blank part `hbn-mount-kf40-blank.ipt` derives the shared blank and adds
  the pocket.
- Tapped holes are modelled at the minor diameter; the DXFs carry the tap
  drill (Ø2.5) for the retainer holes.
- The shaded and auxiliary views on the IDW were replaced by base views from
  arbitrary cameras: Inventor kept an auxiliary view's direction arrow at a
  fixed sheet position inside view D.
- No dimension of the sketch sheets was changed. The insertion length on
  sheet 01 reads (124.85), a reference value from the modelled strap pose
  (sketch: 124.8). T is at station x −6.4725 (sketch −6.47).

## Changed paths

- `hbn-target-mount/`: `hbn-mount.iam`, `hbn-mount-kf40-blank.ipt`,
  `hbn-mount-pipe.ipt`, `hbn-mount-angle-block.ipt`, `hbn-mount-strap.ipt`,
  `hbn-mount-retainer.ipt`, `hbn-slab-30x18x5.ipt`,
  `hbn-mount-icf70-station.iam`, `HBN-mount-A4-JIS.idw`, the three DXFs,
  `hbn-mount-checks.json`, `README.md` and the sidecars.
- `ContentCenter/NW/NW40-blank.ipt`, `ContentCenter/Fastners/M4x30-threaded-stud.ipt`,
  `ContentCenter/Fastners/M4-thin-nut.ipt` and their sidecars.
- `Drawings-PDFs/HBN-mount-A4-JIS.pdf`.

## Verification

Results are in [`hbn-mount-checks.json`](../../hbn-target-mount/hbn-mount-checks.json).

- Mount assembly: 35 constraints, all healthy; no missing references. The
  only interferences are modelled thread overlaps: stud in block 37.31 and
  in pipe 37.48 mm³, strap screws 9.44, retainer screws 10.03, thin nuts
  8.58 mm³ each.
- Station: no interference between the mount and the cross, adapter, ring
  or PALP probe, or between the PALP probe and the station. Closest
  approaches: angle block 3.0 to the cross body, west strap 4.30, retainer
  screw 4.59, retainer 5.09, slab 7.02; PALP nipple 24.7 from the west
  strap; assumed membrane clamp flange 12.2.
- Blank × `NW40_clamp.ipt` reports 74.84 mm³. It comes from the clamp
  model, not the mount: its hinge segments sit 0.515 tighter than the
  flanges allow, and the existing adapter's KF flange overlaps the same
  clamp by 112.97 mm³. The nominal stack leaves 0.17 axial gap.
  Pre-existing ContentCenter issue, recorded and not changed.
- Beam: ray march of the beam line (y 2.4, z −7…+7) at the slab against the
  native solids; table above and in the JSON.
- IDW: six A4 sheets; title-block properties, views, labels and
  annotations checked on 110 dpi renders of the exported PDF after the last
  save. The drawing reopens clean: 6 references, none missing, no
  out-of-date views. The PDF went through `pihti-dedup pdf-strokes --pages
  1-6 --allow-image-xobjects` (74 widths); the extracted text is identical
  before and after.
- DXFs: written from the planar profile face of each native part (outer and
  inner loops on `VISIBLE`, drilled circles on `HOLES`, the retainer holes
  at the Ø2.5 tap drill). They match the sketch DXFs entity for entity
  within 0.001 mm.
- STEP mirror: the 11 new parts and assemblies exported and current
  (1164 / 1166). The stale `BoronProbe_2026_non-bellows.iam` and missing
  `C25K22A4CU.iam` are pre-existing.
- Doctor: queue counts unchanged from the baseline (interrupted saves 1,
  missing files 2, ambiguous 14, generic 21; all pre-existing). Both new
  assembly pages list `Standard (mm).iam`, the template name Inventor embeds
  in a new assembly; the catalog keeps template names off the Missing-file
  queue by design, and both assemblies open with no missing reference.
- `pihti-dedup notes check .`: two pre-existing findings
  (`BoronProbe_2026/README.md`, `Plasma Vessel_2026/README.md`), none in
  the new notes.
- Gates: pytest 545 passed (with a scratch `--basetemp`: the shared
  `pihti-dedup-pytest` folder could not be removed, access denied), ruff
  clean, `git diff --check` clean.
- Inventor ended with no task-owned documents loaded. One annotation save
  opened Inventor's Save Copy As dialog for the invisible drawing (probably a
  transient lock right after the previous save); it was cancelled, the
  unsaved sheet discarded and redone, and later saves run silently with
  retries.

## Pending and assumptions

- The ICF70 cross part is referenced from the git-ignored local staging
  folder, so `hbn-mount-icf70-station.iam` opens only where that folder
  exists.
- The membrane clamp flange in the station is an assumed copy of the CF34
  PALP flange.
- The ISO 7380 head profile differs between the domed-head assumption and
  `M3x6-BHCS.ipt`; measure a received screw.
- Strap screws M3 × 6 through t1.5 engage about 4.25 of the 6 of thread.

## Inventor drawing recipes found

Not yet copied into `.agents/inventor-how-tos.md`, which carries other
uncommitted edits.

- After a session deletes leader notes, or places sketched symbols or
  feature control frames, `GeneralNotes.AddFitted` fails on that drawing for
  the rest of the session. Clear a sheet in one session and save, then
  annotate it in a fresh one, with symbols and frames placed last.
- `SketchedSymbols.Add` and `AddWithLeader` need the prompt strings as a
  typed SAFEARRAY of BSTR; an empty argument fails.
- `DrawingView.ReverseDirection()` is a method; with `Aligned = False` it
  flips a section view to the wanted side.
- An auxiliary view's direction arrow stays at a fixed sheet position when
  the view moves. Use a base view with an arbitrary camera and a leader-note
  arrow instead.
- A failed run can leave the drawing loaded, dirty and with open
  transactions; abort them and `Close(True)` before the next run.
- Set a custom table's `Style` first, then its title, the column widths
  and the three text styles (`ColumnHeaderTextStyle`, `DataTextStyle`,
  `TitleTextStyle`): the style resets them.

## Next steps

1. Kuzmin: strap thickness decision; then update `hbn-mount-strap.ipt`,
   the assembly pose, sheets 01/05 and the strap DXF.
2. Measure the bore and a received button screw; record above.
3. Move the cross part out of staging into a curated folder when the
   Hayashi mini-vessel is curated.
