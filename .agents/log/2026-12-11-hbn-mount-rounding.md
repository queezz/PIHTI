# Round the h-BN target mount (e) after the owner's review

**No failures.** Every sheet was checked at print size after the last save.
No dimension text touches a line, arrow or other text.

**Pending — bore** (unchanged from 10 December). The narrowest real opening
is still not measured. The mount now sweeps Ø30.5 (r 15.25, set by the
beam-side retainer-screw heads): 2.75 per side in the Ø36 CAD cross bore,
4.25 in the Ø39 adapter bore. Check table: `hbn-target-mount/README.md`.

## Goal

queezz reviewed c92fd51 on 11 December 2026. His comments:

- "73.8 on the screw we screw in?? Bad for machine shop."
- "18.69 ±0.05??? … 50.58, also why?"
- "9.4? And 1 on the bottom view is colliding."
- "4.21?? Really? 1.13???"

Relayed by the Dochi-Suzuki session, the rules were:

- Use a whole millimetre unless a fit needs a half.
- Keep a tolerance only if one sentence can say what it protects.
- Show values set at assembly as references.
- Let no text touch anything.

Later in the same pass, queezz added two points:

- "I don't think we need those grooves."
- "You don't show those threaded holes position." On the hole positions:
  "I didn't ask to change hole positions. I asked to show dimensions to the
  shop so they know where to drill."

## Decisions

- **Angle block 04**:
  - Overall 51 × 20 × 18; M4 axis 12 up.
  - Top face 7 to corner A, shoulder 8, channel 31 × 4.5, 15°.
  - The front is 51, not 50: the east shoulder must carry the 9-wide strap's
    outer edge.
  - The channel stays 4.5 deep, a half value, because the 5 slab stands 0.5
    proud for the straps to clamp it.
  - Vent Ø2 at 11; M4 drill 12; back-face groove 1 × 0.5.
  - The floor grooves are removed (owner).
- **Hole positions are unchanged and now dimensioned**:
  - Retainer M3: 7.5 from the west channel wall, 16 pitch, 3.5 below the
    floor. These are the positions modelled before the owner's comment; the
    half values follow from centring the 16 pitch in the 31 channel.
  - Strap M3 in view D: 3.5 outside the channel wall and 3.5 from the side
    face, alongside the existing 38 × 11.
  - The 15° moved to corner B against a horizontal; the old construction to
    the M4-axis intersection is gone.
- **Strap 05**: 20 × 9. The 0.4 came off the outer edge. The pressing edge
  and the hole-to-pressing-edge distance of 6 are unchanged, so the edges
  stay at u ±13 from T. The strap now rests at 4.10° (was 2.32°).
- **Retainer 06**:
  - Corner cut 5 × 1.5 (was 4.21 × 1.13).
  - The cut keeps the retainer inside the block's bottom outline. Without it
    the corner would sit 0.59 below the block and the swept radius would grow
    to about 16.1. The rounded cut leaves 0.70 clear.
  - Holes 3 from the cut edge (was 2.8), 7 from the end, 16 pitch. The vent
    window moved to 6–8.
- **Pipe 03**: 64 (was 64.3), vents at 8 and 14 from the ends, C0.5.
- **Sheet 01**:
  - Depth is a reference value, (73) 組立時に設定, set at assembly to 73 ±1
    with the thin nut (lab step 1).
  - T is (103) and the reach is (124).
- **Tolerances**: only ⊥0.2 B stays; a tilted pipe tilts the target. Removed:
  73.8 ±0.4, 18.69 ±0.05, 30.4 +0.1/0 and 12 ±0.05.

## Changed paths

- `hbn-target-mount/hbn-mount-angle-block.ipt`, `hbn-mount-strap.ipt`,
  `hbn-mount-retainer.ipt`, `hbn-mount-pipe.ipt`, `hbn-mount.iam`
- `hbn-target-mount/HBN-mount-A4-JIS.idw`,
  `Drawings-PDFs/HBN-mount-A4-JIS.pdf`
- `hbn-target-mount/HBN-mount-04-angle-block-profile.dxf`,
  `HBN-mount-05-strap.dxf`, `HBN-mount-06-retainer.dxf`
- `hbn-target-mount/README.md`, the five sidecars, `hbn-mount-checks.json`.
  The c92fd51 values are kept under `history_before_rounding_2026_12_11`.
- `thesis-configurations/README.md` and `PIHTI-Suzuki-B4-2026-checks.json`:
  reach to mount (e) re-measured.

## Verification

- **Mount**: 40 constraints, all healthy; 10 references, none missing. The
  12 interferences are the modelled thread overlaps only (stud, nuts, M3
  screws in minor-diameter holes).
- **Station**: 18 constraints, healthy. The only interference is the
  pre-existing blank × clamp overlap (74.84). Minimum distances to the cross:
  - block 3.0;
  - west strap 4.82;
  - retainer 5.42;
  - retainer screws 5.12.
- **T**: (102.8287, 2.4007) in the mount frame, against (102.8495, 2.4)
  before. That is −0.02 along the beam line and +0.0007 off it.
- **Strap pressing edges**: at u ±13.0 from T, unchanged.
- **Envelope**: r 15.25 (Ø30.5; was 15.38).
- **Beam pencil**: 8.81 at z 0 and 7.79 at z ±5.5.
- **Ray march** in the CAD pose: 8.15 with the domed head; with the
  pihti-cad head, 8.15 at z 0 and 7.05 at z ±5.5. The scan needs 6.5.
- **Plume**: 0 of 700 rays blocked.
- **Suzuki thesis assembly**: mount (e) to the PALP at PLD is 12.72 (was
  12.67). Contact comes 15.11 past PLD; the membrane is still at −203.70.
- **Drawing**:
  - All six sheets were rendered at 200 dpi, with 300–400 dpi zooms of every
    moved text.
  - The PDF went through `pihti-dedup pdf-strokes --pages 1-6
    --allow-image-xobjects` (69 widths); the extracted text is identical.
- **DXFs**:
  - Block: 13 lines with no grooves, plus the 2 retainer holes at the Ø2.5
    tap drill.
  - Strap: 20 × 9 with Ø3.4 at (4.5, 6) and (15.5, 6).
  - Retainer: 30 × 11, 5 × 1.5 cut, window 6–8, Ø3.4 at (7, 3) and (23, 3).
- **STEP mirror**: the block, mount, station, Suzuki and its PDP/PLD copies
  are current. The stale `BoronProbe_2026_non-bellows.iam` and missing
  `C25K22A4CU.iam` are pre-existing.
- **Inventor at handoff**:
  - No task-owned document is loaded.
  - The owner's six dirty documents are still dirty and were not saved.

## Inventor recipes found

These go in `.agents/inventor-how-tos.md` once queezz's uncommitted edits to
it are in.

- **Deleting sketch lines that a profile uses, then joining by `Merge`**:
  the second run left lines without end points and the extrusion lost its
  body. Repair: delete the broken lines, redraw them from the surviving
  points with `AddByTwoPoints`, then `Update2`. Then remove duplicate lines
  by end points.
- **Redrawn faces break mates**: mates to the redrawn faces fail (health
  11780). Re-adding them with `AddMateConstraint` solved two straps into a
  flipped branch, moving them 7.8 and 9.1. Set the previous transforms back
  and `Update2`; then nudge 0.5° and re-solve until the pose returns. That
  also cleared two zero-volume "interferences" left by the hand-set pose.
- **Repeated invisible opens**: each `Documents.Open` of a document already
  loaded adds a reference, so `Close(True)` returns but the document stays.
  Call `ReleaseReference()` until it unloads; drawing first, clean documents
  only. The STEP mirror refuses to export a file while it is loaded.
- **`Text.Origin` on short dimensions**: it is silently ignored when the text
  sits between the extension lines. Pass the outside text point to
  `AddLinear` instead. On angular dimensions it can flip 15° to 165°. Put
  the angular text point on the bisector, at a radius where the wedge is
  wider than the text.
- **Near-parallel lines**: a line-to-line linear dimension between faces
  about 1e-7 rad off parallel is refused. Measure line to point instead.
- **View sketches persist**: `clear_sheet` does not remove them; the A-A view
  had collected about ten copies of old construction lines, all printing.
  Delete them before redrawing.

## Retainer vent window removed (same day, after f4e1c33)

queezz asked why retainer 06 had a slot: "We don't need that slit… no slit is
more than fine." The 26 × 2 R1 window was a vent: it opened the corner
between the slab, the block floor and the retainer to vacuum.

His rule, now in `hbn-target-mount/README.md`: a gap between flat parts in
vacuum needs no vent. A dead thread does need one: it leaves a gas pocket
at the end of a long, thin helical gap, which pumps slowly.

Every tapped hole in the mount meets the rule:

- **Block M4:** vented at its bottom by the Ø2 hole.
- **M3 holes:** all drilled through.
- **Pipe M4:** opens into a bore vented by the two Ø1.5 cross holes.

By the same rule the pipe's end-face slits and the block's 1 × 0.5
back-face groove were flat-gap vents; he had them removed too (next
section).

- **Change:** deleted the `Vent window 26 x 2` cut and its sketch from
  `hbn-mount-retainer.ipt`; 9 faces, +51.14 mm³. Sheet 06 lost the window's
  26, 2 and 6 dimensions, its leader and the note sentence; the 11 moved
  next to the part. `HBN-mount-06-retainer.dxf` is the outline and two holes.
- **Checks, unchanged from f4e1c33:**
  - Mount: 40 constraints healthy, nothing moved, the 12 thread overlaps
    only.
  - Station: all 107 values the same.
  - Envelope Ø30.5; pencil 7.79; plume 0 of 700 rays blocked.
  - Suzuki reach: 12.72 at PLD and contact 15.11 past it.
  - The block and strap DXFs are byte-identical.
- **Recipe:** after a part change, an annotation run read the drawing
  before its views had updated, and placed no centre marks. Update and save
  the drawing first, release it, then annotate.

## Pipe end slits and block back-face groove removed (after c89b982)

queezz: "Yes, remove both."

- **Pipe:** deleted `Slit blank end` and `Slit block end` and their
  sketches; 11 faces, +2.66 mm³. The chamfer feature was misnamed
  `C0.3 blank end`; its geometry was C0.5, as sheet 03 says, and it is now
  named `C0.5 blank end`.
- **Block:** in `Wire profile`, deleted the three groove lines and the
  upper back line, extended the lower back line to (0, 20) and merged it
  with the top line. 9 lines, 20 faces, +7.41 mm³ (the 9 mm³ groove less
  the part the M4 drill already removed).
- **Assembly:** no mate lost its face. 40 constraints healthy and nothing
  moved, so no mate was re-pointed and no strap re-solved.
- **Sheet 03:** the slit dimensions, the `すり割り（両端）` leader and the
  word すり割り in the note are gone. The end view stays; it shows the
  thread end.
- **Sheet 04:** the groove line is gone from the M4 leader. The back-face
  M4 is now whole circles; the 12 picks a circle.
- **DXF 04:** 9 lines and 2 holes; the back edge runs (0, 0) to (0, 20).
  The strap and retainer DXFs are byte-identical.
- **Checks:**
  - Mount: the same 12 thread overlaps. Pipe × stud 40.02 mm³ (was 39.64)
    and block × stud 37.87 mm³ (was 37.48), because the threads are now
    whole.
  - Station: all 107 values the same.
  - Envelope Ø30.5; pencil 7.79; plume 0 of 700.
  - Suzuki reach: 12.72 at PLD and contact 15.11 past it.

Every tapped hole still has a vent path: the block M4 through the Ø2, the
M3 holes drilled through, the pipe M4 into the bore and out through the
cross holes.

## Pipe or rod; Kuzmin welds (after c769e98)

queezz, on sheet 03, relayed by Dochi-Suzuki: "The pipe, the shop might
have ready stock for the rod, but maybe no pipe. We should mark in notes
that rod is fine, and diameter is anything, what we care about is the
matching hole in the flange, and the M4 thread, and the vacuum thread
relive, that hole there. That's it." And: "flange and pipe/rod are needed
soon, so I can weld before I move."

Decisions:

- **Model:** stays a pipe, as one valid way to make 03. The name stays
  "Pipe" on every sheet. The parts list says `Pipe Ø6 (rod OK)`, and the
  sheet 03 subtitle says パイプまたは丸棒, 外径は在庫品で可（Ø6 以上）.
- **Ø6:** a reference `(Ø6)` on sheets 02 and 03. The sheet 02 note has 工作室
  machine the pocket to the actual outside diameter of 03, as a clearance
  fit. Ø6 is the floor, set by the M4 wall.
- **No upper limit:** the closest plume ray passes 37.96 from the 03 axis.
  The beam reaches the target from past it, and the block (r 15.25) sets
  the sweep.
- **Dead thread in a rod:** the old Ø3.3 drill 12 deep relied on the pipe
  bore and stopped short of the cross hole 14 from the end, so a rod's
  thread would have been dead. The drill is now 16 deep, which takes the
  full diameter past the hole's far edge (14.75). Thread depth stays 10.
- **Pipe bore:** must be Ø3 or less, or the M4 is not full.
- **Second cross hole:** for a rod, the hole 8 from the blank end is not
  needed. It stays drawn, because it vents a pipe's bore.
- **Sheet 01:** 工作室 makes 02–06 and hands them over unwelded. The TIG tack
  (three tacks, ⊥0.2 B) is now 研究室 step 1, done by Kuzmin. The steps are
  renumbered 1–4, and the note spacing is 0.40 to keep clear of the title
  block.
- **Urgency:** "02 and 03 first" stays in the order and Suzuki's plan, not
  on the sheets.

Checks: pipe drill 16 deep, thread 10, part healthy. The volume
change (−4.31 mm³) matches the extra minor-diameter cut less the
cross-hole overlap. Mount: 40 constraints healthy, nothing moved; the same
12 overlaps with the same volumes. Station: all 107 values the same.
Envelope, pencil 7.79 and plume 0 of 700 unchanged. Suzuki reach 12.72. All
three DXFs are byte-identical to c769e98.

## Next steps

- queezz: measure the narrowest bore. The table is in
  `hbn-target-mount/README.md`.
- Dochi-Suzuki takes this revision (PDF only; the DXFs are unchanged) into
  Suzuki's `RELEASE/machine-shop`. c769e98 is already there.
- The order asks for 02 and 03 first, so Kuzmin can weld before he moves.
- The interference lists in `PIHTI-Suzuki-B4-2026-checks.json` still carry
  the mount's internal thread overlaps at their 10 December positions.
  Refresh them at the next full thesis check.
