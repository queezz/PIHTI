# Correct Hall OLED mounts and shorten XT60 nut holders

The owner identified two omissions in the preceding panel revision: the actual
front PCB has a female socket below the OLED, and the simple front had no
positive attachment for its loose holder. The owner specified a standard female
socket, then rejected the long XT60 insert posts and selected simple nut
holders. No screen or live desktop/browser access was used.

## Simple front

Rebuilt `LK-Hall-simple-oled-front-panel.ipt` around four integral supported
mounting lands and blind M2 pilots, following the proven 21 × 23 mm OLED pattern.
The screen mounts directly with four M2 × 3 screws; the loose angled holder and
surround are removed from `Hall-simple-oled-display-module.iam`. The actual
display area is centered on the final panel. The original outer interface,
returns and four M3 panel stations remain. Copper-pad take-up, glass/flex relief
and the header's solder tips are included.

The complete-box check exposed a long OLED pin tip touching the existing shelf.
The Hall-only simple reference trims the four exposed pin ends by 1.373 mm,
leaving 4.469 mm. This physical preparation is stated in the print instructions;
the sandwich and sleeve are unchanged. Wire plugs and flexible bends still need
a physical check. The nominal blind-pilot floor is 0.51 mm, screw engagement
about 1.98 mm and tip clearance 0.32 mm; M2 × 4 screws must not be substituted.

## Socketed PCB front

Added the actual KiCad library 8.5 mm female socket and standard 2.54 mm male
strip as separate linked native parts. The male strip retains its full 6 mm
mating pins; only the OLED solder tails are trimmed. The laminate gap is
11.04 mm. New 11.04/11.02 mm annular supports and M1.6 × 16 screws replace the
short supports and M1.6 × 8 screws. Existing M1.6 nuts remain in this OLED stack.

`Hall-socketed-OLED-mount.iam` has a grounded socket datum and origin-plane
relationships for its supported components. The main front clears the complete
board/socket. A separate `LK-Hall-socketed-OLED-bezel.ipt` encloses the raised
display and uses the original four carrier stations with M2 × 12 screws. The
main plate and bezel both print flat. Bezel thread engagement is about 4.06 mm;
the roof clears glass by 0.475 mm and the nearest screw head by 0.375 mm.
Rebound the board-screw seat relationships after making the through clearances.
The new socketed cap variant has 12.34 mm finger pads and 14.14 mm total height,
standing 0.8 mm above the taller bezel. Its capture geometry, switch positions
and 0.4 mm modeled travel remain. The original short cap is preserved.

## Compact XT60 nut holders

Replaced the 16 mm insert posts with 4 mm side-loading nut holders, two ordinary
M3 nuts and M3 × 10 button-head screws in the shared rear module. Removed the
insert occurrences and obsolete insert pilot geometry. The 5.8 mm across-flats,
2.6 mm-deep pockets accept the repo's 5.5 × 2.4 mm nuts with 0.15 mm clearance at
each flat and 0.2 mm axially. A 0.8 mm rear roof captures the nut axially; hex
walls stop rotation. Inner relief avoids thin walls beside the XT60 body.
Start both flange screws before closing the box; the open loading sides are
not snap retainers. Native checks measured 0.5 mm case clearance for each nut
and no collision at six loading positions from seated to 8 mm outward.
The shaped flange seat, body opening and original panel returns remain.

## Reference fidelity

The saved shared OLED's Primary state had an 18.9 × 22.44 mm hole pattern;
disabling its repeated move features restored the proven 21 × 23 mm pattern.
Created checked Hall-only references, removed the redundant moves with zero
solid differences, and retained separate headed/headerless versions. The shared
OLED file is byte-unchanged. Other legacy parents of its Primary state are
outside this Hall revision; the model-state discrepancy is recorded with source
hashes in `hall-oled-connector-provenance.json` for follow-up.

The two source STEP assets are unchanged installed KiCad 9 library models with
their original appearances. They are each one library solid; they were not
fused by this task. Both source files, native downstream trims and attribution
are durable beside the assemblies. Explicit Git attributes preserve these
vendor STEP bytes, including their existing license-comment whitespace. No
board files, generators or ordered fab
outputs were changed. Read-only duplicate inventory preceded imports: 192
files, two existing byte-duplicate groups, one same-name/different-size group;
no archive cleanup.

## Verification and outputs

`hall-oled-fronts-fit-check.json` records both complete boxes, native
reference/feature/relationship health and 15 cap positions. No unexpected solid
contacts remain. Recorded contacts are plastic screw engagement, cosmetic
threads, pin/solder or mated socket contacts, the inherited switch socket fit
and small nominal M2 underhead-fillet contact at the board's modeled drill edges.
The simple copper lands were adjusted to remove the actual PCB interference.

All seven new STL files under `stl/hall-current-logger-oled-fronts/` reload closed,
consistently wound, positive-volume and bed-oriented. Maximum volume error is
below 0.04%. Native part numbers identify the actual M2 × 12 and spacer lengths;
their metadata corrections were verified to change no solid geometry.
Source/STEP/STL hashes and transformations are in the manifest. Older front
exports are retained and clearly marked superseded. The new rear STL replaces
the earlier insert-post rear in the slicer. The already printed sleeve is
unchanged; its hash is checked against the previous record.

Offline views show the integral mounting posts, screen/screws lifted away,
the connector stack, compact nut holders and both complete boxes. Native STEP
mirrors for all 19 affected files are current. Doctor: 1002 current, 147
pre-existing stale, one pre-existing missing, zero blockers, out of 1150 native
files. The missing item
remains `BoronProbe_2026/parts/C25K22A4CU.iam`.

The task began with no loaded background documents. All task-acquired
background documents, including an unnamed import trial, were released; no
visible owner documents were closed or shared sources saved. Scratch work stayed
outside Dropbox. Native fit is not a physical print test. Verify the actual
socket, screws, printed pilots and wire plugs during assembly.

Final whitespace and strict MkDocs checks passed. Notes check retains two
pre-existing missing-summary findings in `BoronProbe_2026/README.md` and
`Plasma Vessel_2026/README.md`; no new note findings. Final mirror status matches
the counts above, with zero Doctor blockers. All seven STL source/hash checks
passed after export, and the six saved offline views were visually reviewed.

The owner's concurrent edit to
`3D-printing/modular-sensor-box/sensor-box-upper-mount-spacer.3mf` was not made
by this task and is left untouched and uncommitted. The Hall changes are saved
in a local commit; no push.
