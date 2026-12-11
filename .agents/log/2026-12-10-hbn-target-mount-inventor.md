# Model the h-BN target mount (e) in Inventor

**Superseded geometry (11 December).** The owner's rounding review changed the block, strap, retainer and pipe dimensions, the depth (now (73) set at assembly) and the clearances below. The current values are in [2026-12-11-hbn-mount-rounding.md](2026-12-11-hbn-mount-rounding.md) and `hbn-target-mount/README.md`.

**Resolved — strap screw heads no longer clip the scan.** The first
build (t1.5) left the beam clean only to u 6.2 (domed ISO 7380 head) or
u 5.05 (pihti-cad `M3x6-BHCS` head) at the strap-screw rows z = ±5.5, and to
u 6.55 at z = 0; the scan runs to u 6.5. The sketch sheets had claimed 6.75
for a strap lying on its inner edge (tilt 1.83°); in the assembly the strap
rests on the slab corner and the block shoulder (tilt 2.32°). Decided the
same day from the beam table: strap 05 is t1.0. Retainer 06 followed to
t1.0 because it moves neither the slab nor any clearance the wrong way, so
both still cut from one sheet. Rechecked in the CAD pose: clean to u 8.05
(domed head) / 6.9 (pihti-cad head) at z = ±5.5 and 8.4 at z = 0 with both
heads. Pencil rays against the native solids give 7.66 at z = ±5.5 and 9.0
at z = 0. Rejected alternatives: screws at u 20 (a 0.67 ligament outside the
Ø3.4 hole on the 9.4 strap), shoulder step −0.8 and M2.5 heads (neither
clears 6.5 with the pihti-cad head).

**Two retainers (owner, same day).** Retainer 06 is two off, the same part
on the block's bottom and top faces, caging the slab in z. The slab is
30 × 17.5 ±0.1 × 5 and stands on the bottom retainer with 0.5 nominal play
under the top one (0.2–0.8 for the block at 18 ±0.2). The beam numbers do
not change. 0 of 700 rays from scan spots to the Ø15 membrane aperture touch
any mount part. The top retainer and its screws come 5.42 and 5.03 from the
cross, the same as the bottom pair.

**Pending — bore.** The real narrowest opening (reducer, gasket, cross arm)
is not measured. The mount envelope is r 15.38 about the port axis, set by
the east retainer-screw heads (top and bottom alike): 2.62 per side in the CAD cross bore Ø36, 4.12
in the Ø39 adapter bore. The first report gave r 15.75 and blamed a strap
screw. The radius was right for t1.5 but came from the same retainer screw:
the check script had misfiled the retainer, its screws and the slab under
strap-screw labels. Moving the t1.0 retainer side back 0.5 reproduces
15.752 exactly.

**Pending — open values kept as drawn:** pocket depth 2.5; stud M4 × 30
(× 35 open).

## Check for Kuzmin

| Check | View | Datum | Result |
| --- | --- | --- | --- |
| Narrowest bore, reducer → gasket → cross arm | sheet 01, section A-A | port axis | Ø |
| ISO 7380 M3 head of the screws received: dk, k | — | head seat | dk  / k |

## Revision to t1.0 (same day)

- `hbn-mount-strap.ipt`, `hbn-mount-retainer.ipt`: plate extrusion and the
  hole-sketch work plane 1.5 → 1.0; volumes exactly 2/3, same faces; Stock
  Number `SUS304 2B t1.0`.
- `hbn-mount.iam`: the strap pose is set by its bottom face (slab corner,
  shoulder), so it does not move; the four strap-screw seat offsets drop
  0.5004 (1.7546 → 1.2542, i.e. 0.5 / cos 2.324°). The retainer's top face
  stays mated to the block underside, which carries the slab; its outer
  face and screws move 0.5 toward the block. 35 constraints healthy;
  station 18 healthy; both saved.
- Drawing: sheet 01 parts table `SUS304 t1.0` for 05 and 06, insertion length
  (124.85) → (124.7); sheets 05 and 06 板厚 1.0 and thickness 1. The DXFs carry no
  thickness and re-export byte-identical.
- Screw engagement: strap screws M3 × 6 through t1.0 about 4.75 of 6 thread
  (was 4.25); retainer screws 5.0 (was 4.5).

## Revision to two retainers (same day)

- `hbn-slab-30x18x5.ipt`: the extrude 18 → 17.5, symmetric about the
  front-face centre; part number and description updated. Then renamed to
  `hbn-slab-30x17.5x5.ipt` with `pihti-dedup rename --repair` (sidecar
  moved, ledger entry `e38e2f024789479c`, `hbn-mount.iam` repointed through
  Inventor).
- `hbn-mount-angle-block.ipt`: a cosmetic M3x0.5 thread, 6 long, from the
  top face on both retainer holes; the hole feature keeps its 6 from the
  bottom. No new holes.
- `hbn-mount.iam`: bottom retainer and screws renamed (`06 Retainer -
  bottom`, `Button screw M3x6 - bottom retainer 1/2`); `06 Retainer - top`
  added, its bottom face on the block's top face and both holes on the block
  holes; two screws inserted from above. 40 constraints, all healthy. After
  the slab edit, `Update2` left the slab mate stale (reported up to date
  with a 0.25 gap); `Rebuild2` re-solved it: slab z −9.0 to 8.5, play to the
  top retainer 0.50, top retainer 0.50 from both straps.
- Drawing: sheet 01 parts table Retainer 2, Button screw 8, slab
  30 × 17.5 × 5; callout "Button screw M3 × 6 (8)"; Kuzmin step 2 now
  bottom retainer, slab, top retainer, then the straps. Sheet 04 retainer
  holes "有効ねじ深さ 6（両側から）". Sheet 06 製作数量 2個 and its note.

## Shop QC pass (same day)

Dochi-Suzuki relayed queezz on sheets 01 and 02: "Machine shop drawing needs QC. A lot of collisions. Also check that we don't over-speck the details. Metal is SUS, whatever. Ah, the pipe should weld to standard KF SUS. The shop can buy stock, we don't teach them that!"

- Sheet 01 subtitle: クロス側面ポート (was 西ポート, wrong: the West port carries the viewport).
- Materials are "SUS" with no grade or finish. The angle block is SUS too: `hbn-mount-angle-block.ipt` is now Stainless Steel, 83.3 g.
- The parts table has no Stock column and no standard numbers. The existing NW40 ring, clamp and adapter rows are gone.
- The weld note states the requirement: three TIG tacks into a bought SUS KF40 blank, no full-circumference weld, ⊥0.2 B, ultrasonic cleaning without pickling. Dochi-Suzuki corrected a first "weld, no closed space" version from queezz's earlier rule; only the tack sequence and the pocket-bottom placement went.
- Lab steps are marked 研究室： instead of Kuzmin：, since queezz is leaving. 工作室 buys all stock; the slab is cut from the lab's 10 mm BN plate.
- Dropped as method or over-specification:
  - the blank's reference dimensions, ISO 2861, the MKS number, the runout setup and 隅 R0.2;
  - the pocket and pipe fit numbers, now "Pipe 03 がすきまばめで入ること";
  - the pipe's vendor example, h8 and Ra 1.6;
  - 15° 同一段取り, ±0.1° on the 15°, C0.3 and Ra 3.2 on the block;
  - the wire-cut stacking, スタート穴可 and 平面度 0.1 on 05 and 06.
  Tolerances remain on 73.8, 30.4, 12, 18.69 and ⊥0.2. Sheet 02's ◎Ø0.05 F and datum F went on 11 December (Dochi-Suzuki): F had lost its feature when the reference diameters went, and the plume calculation puts membrane evenness at 0.01–0.02 per mm of sideways target shift, so the general tolerance is enough.
- Collisions fixed:
  - the leaders on 01 are spread and ordered;
  - the dimension rows on 01 and 04 are spaced;
  - the section letters on 01 sit beside the cutting-plane arrows;
  - the detail letter C on 02 sits outside the part;
  - 4.7 on 04 moved outside the block and 15° to the open seat;
  - the corner dimensions on 06 are spread.
  Sheet 04's code unpacked the view origin as `yb, xb` (x into y), which put its bottom dimensions on the outline and floated the origin O.
- `ViewAnnotation.TextPosition` maps its input affinely, (input + view centre) × scale. `annot.py` measures the map before setting a letter.
- DXFs re-exported byte-identical; no geometry changed.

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
- No dimension of the sketch sheets was changed apart from the owner's
  t1.0 for strap 05 and retainer 06. The insertion length on sheet 01 reads
  (124.7), a reference value from the modelled strap pose (sketch: 124.8 at
  t1.5; the first build read 124.85). T is at station x −6.4725 (sketch
  −6.47).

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

- Mount assembly (two retainers): 40 constraints, all healthy; no missing
  references. The only interferences are modelled thread overlaps: stud in
  block 37.31 and in pipe 37.48 mm³, strap screws 10.60 (9.44 at t1.5), the
  four retainer screws 11.19 each (10.03), thin nuts 8.58 mm³ each.
- Station (t1.0): no interference between the mount and the cross,
  adapter, ring or PALP probe, or between the PALP probe and the station.
  Closest approaches to the cross body: angle block 3.0 (unchanged, the
  closest), west strap 4.63 (4.30 at t1.5), retainer screw 5.03 (4.59),
  retainer 5.42 (5.09), top retainer 5.42 and its screw 5.03 (second
  retainer), west strap screws 5.60 (5.22), slab 7.02, east strap
  screws 8.15 (8.46: they drop 0.5 toward the south wall). PALP nipple 25.2
  from a west strap screw (24.7); assumed membrane clamp flange 12.7
  (12.2).
- Blank × `NW40_clamp.ipt` reports 74.84 mm³. It comes from the clamp
  model, not the mount: its hinge segments sit 0.515 tighter than the
  flanges allow, and the existing adapter's KF flange overlaps the same
  clamp by 112.97 mm³. The nominal stack leaves 0.17 axial gap.
  Pre-existing ContentCenter issue, recorded and not changed.
- Beam: ray march from the east viewport onto the scan (u along the face,
  z −7…+7) with the CAD strap pose and two head shapes, plus pencil rays
  against the native solids of the STEP mirror copy; numbers above and in
  the JSON, with earlier results under `history_t1.5` and
  `history_one_retainer_t1.0_slab_18`. With two retainers and the 17.5
  slab: unchanged (8.4 / 8.05 domed, 8.4 / 6.9 pihti-cad at z 0 / ±5.5;
  pencil 9.0 / 7.66). Plume: 700 straight rays from 28 scan spots
  (u −1…6.5, z −7…7) to the centre and rim of the Ø15 membrane aperture;
  none touches a mount part.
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
  After the t1.0 revision the strap, retainer, mount and station copies
  were exported again; after the two-retainer revision the block, slab,
  mount and station. All current. The mirror still holds
  `hbn-slab-30x18x5.ipt.step` from the first export; it has no source now
  and the mirror ignores it, so I left it for the owner to delete.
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
- The ISO 7380 head profile matters less now that both head models
  clear, but a received screw is still worth measuring.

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
- After editing a part while its assembly is closed, `Update2` on the
  reopened assembly can leave a mate to the changed face unsolved while it
  still reports up to date. `Rebuild2` re-solves it; measure a gap to check.
- A drawing opened only to read curves goes dirty when its views re-solve
  against changed parts, and `Close(True)` then left it loaded. Saving it
  (nothing else had changed) and closing worked.
- Set a custom table's `Style` first, then its title, the column widths
  and the three text styles (`ColumnHeaderTextStyle`, `DataTextStyle`,
  `TitleTextStyle`): the style resets them.

## Next steps

1. Measure the bore and a received button screw; record above.
2. Move the cross part out of staging into a curated folder when the
   Hayashi mini-vessel is curated.
