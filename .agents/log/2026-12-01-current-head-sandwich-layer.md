# Current head on an added sandwich layer

Superseded later the same day by
[the Hall correction and inward-trial pass](2026-12-01-hall-current-corrections-and-inward-trial.md).
The dimensions and gray import below record the rejected first iteration.

## Goal and decisions

Owner rejected the former extended front bay: add a plate below the red shelf,
face the sensor outward, use one rear XT60 socket and an internal loop; no wires
or conductor holes through the box. Preserve the successful display module.

The new TC-current-layer-fit.iam keeps the four-module top structure. A new
TC-current-head-layer.iam is nested inside the variant sandwich. Nominal width
60 -> 100 mm; sleeve length remains 113.291 mm. Front/rear outline expands on
the added-layer side. Controls and original panel fixings stay at their positions.
The front blank wing has the original Y=6.35 mm retaining-lip land and R4.7 corners.

Plate X=29..32 mm, PCB underside X=36, sensor outward +X. Four 4 mm bosses with
5 mm deep Ø2.5 pilots use the real 57 x 39 mm head pattern and M3 x 6 screws.
Reused outer frame at X=64..67; previous frame is inner support. Four 100 mm rods
span X=-30.1..69.9, with reused M3 nuts. Plain Ø7 / Ø3.2 spacers: 2 and 32 mm.
XT60E-F centre X=49.7, Z=0, flange bears at rear Y=48. Actual body and flange
holes clear the new rear wing; two M3 x 10 screws and nuts complete the fixing.

Stitched the existing head reference shells in place. It now contains a real
10457.17 mm3 PCB/component/sensor solid and the original tiny resistor solid.
No duplicated electronic reference parts. All unchanged electronics and frames
are shared. New size variants have distinct names because their geometry differs.

## Changed

Thirteen new native parts/assemblies under ElectronicsBox/esp32-current-logger,
existing LK-current-head-revA-reference.ipt, three machine-readable checks,
folder README and the headless STEP-rendered current-layer-head.png; changelog
and this log. No fabrication STLs requested or published. STEP mirrors are
machine-local and remain outside curated source.

## Verification

All native feature/relationship and reference checks pass, including six inherited
top mates. The additions are grounded for fit review. Independent BRep checks
cover 215 leaves and 810 broad-phase candidate pairs. Contacts are eight rod/nut
threads, four head screw/plastic pilot engagements and four inherited display
screw/plastic pilot engagements. No board, housing or connector collision.
Pin-tail/plate gap 2.095 mm; sensor/outer-frame gap 5.505 mm. Plate and connector
mounts match source hole geometry. The saved head-layer STEP was rendered offline
and inspected; no live CAD view was used for design verification.

Doctor rules and STEP status reviewed before editing, after saves and after exports.
All 14 affected files have current mirrors and zero Doctor blockers. Baseline five
stale mirrors remain: BoronProbe_2026_non-bellows, two-section-bellows-on-bearings,
sliding-assembly, TempLoggerRev1 and TempLoggerBox-v2. Missing C25K22A4CU.iam in
BoronProbe predates this task. Local catalog HTTP was down; used its shared saved-
file Doctor rules through StepMirror rather than pretending the service was healthy.

Repository gates: `git diff --check` passes and `mkdocs build --strict` passes.
`pihti-dedup notes check .` reports only the two pre-existing missing summary
sentences in BoronProbe_2026/README.md and Plasma Vessel_2026/README.md. No
software implementation changed; native and geometric checks cover this CAD work.

## Native session ownership and recovery

Initial snapshot contained the owner's TempController-v2 session/dependencies only;
logger files were opened invisibly by this task. A Replace operation stopped
returning. User explicitly approved inspecting Inventor. Approved inspection found
Home with Executing Replace Component and no dialog. Stopped only this task's build
client and own command; recovered via saved variants and background placements.
No owner process or render was stopped. Original visible documents were not closed.

Automatic review rejected broad cleanup and then a dirty-parent exception. Restricted
cleanup to explicitly created, saved, invisible files. User separately approved
closing the automatic inspection update in original TC-logger-display-module.iam;
that update was discarded. Its disk source was not changed. Thirteen created files
were closed cleanly, exporters owned/released their source opens, and the original
read-only logger parents were released. An optional model-state comparison stalled
and its exact helper was stopped, without stopping Inventor. Two clean initialized
inspection entries (original sleeve and a temporary native spacer backup) resisted
release and were preserved rather than forcing a global document close; see the
ownership check. No dirty logger work document remains.

Inventor auto-resaved the shared OLED spacer factory and mount while saving the
new display-module copy. Both were initially clean in Git; exact pre-task native
OldVersions backups matched their Git HEAD bytes. After their source documents were
unloaded and references checked, restored those exact bytes/timestamps. STEP status
returned to the original five stale / one missing baseline. No source OLED mount
or spacer geometry change belongs to this task. The original three dirty ambient-
logger files and unrelated November notes/DXFs remain outside the staged change.

## Next

Dry-assemble the printed layer and choose the actual wire-loop bend/route through
the existing sensor aperture and rear XT60. The metal shielding requirements, if
still wanted, need a separate material/grounding pass; no unsupported voltage or
shielding claim is attached to this mechanical layout.
