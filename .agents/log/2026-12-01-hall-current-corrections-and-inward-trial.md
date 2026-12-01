# Hall current logger corrections and inward trial

## Goal and decisions

Apply the owner's printed enclosure patterns and PCB export workflow, then try
the sensor inward in a separate complete assembly. This supersedes the rejected
first iteration in `2026-12-01-current-head-sandwich-layer.md`.

- `Hall-current-logger.iam`: outward, nominal width 95 mm. Sensor top
  X=58.495 mm is 0.505 mm inside the far white frame. Four 27 mm rounded
  rectangular outer posts, additional panel fixings and 95 mm rods complete it.
- `Hall-current-inward-trial.iam`: separate 65 mm box, 30 mm narrower. PCB
  underside X=26 mm, sensor facing -X into the middle section. The full Hall
  plate at X=29..32 mm closes that end of the sandwich; no extra outer frame or
  outer posts. Rods are 65 mm. Separate sleeve/panels/shelf/head plate preserve
  the outward design. RTC and its mounting pattern move down 0.8 mm together.
- Both retain length 113.291421 mm, centered display/carrier/keys, one rear
  XT60, tested USB/SD access, and the original shared electronics. Removed
  the weather opening and padded front wing. No conductor case holes or wires.
  Both sleeve text sketches now read `Hall Logger`; original donor files retain
  their labels. Only the engraving text changed in this final refinement.
- A 29 mm variant of the tested green post meets the full plate directly,
  preserving world X=20 mm panel screw stations. Removed the redundant inner
  white frame and four 2 mm shims. Rebuilt 49 frame constraints against the
  coincident assembly origin and checked unchanged original poses.
- Reused the red shelf's rounded outline, perimeter chamfers and 45-degree
  tapered boss roots. Copper seats are 3.965 mm outward / 2.965 mm inward.
  Both use M3x6 screws. The inward pilots leave a 1 mm closed floor and
  measured 0.545 mm tip clearance. Pin-tail gaps: 2.095 / 1.095 mm.
- Copied the actual finished XT60 negative from
  `TempController-v2/tc-back-panel-150W.ipt`, including polarized corners and
  screw seats. Body opening 18.9 x 11.6 mm, flange pitch 25 mm, M3x10 screws
  and nuts. Centres: outward X=47.2, inward X=19.5 mm.
- Feet follow outer edges. Temporary +10 mm width/depth testing preserved the
  offsets. Final native pad centres are +/-40 mm for 95 mm and +/-25 mm for
  65 mm; lateral inset 7.6 mm, end insets 8.895711 / 9.395711 mm.

## PCB fidelity and instructions

Read Fleet and `labkeeper-boards` source/export implementation. Exported the
saved Rev A PCB without board regeneration, routing, Gerbers or source edits.
`current-head-import-check.json` records source commit, PCB/STEP hashes, exact
KiCad options and two StepReaderData messages loading U3/U2 library models.
The exporter returned zero. `current-head-revA.step` is the durable linked source.
Its scoped Git attributes preserve the export byte-for-byte, including the
exporter's whitespace, so checkout cannot invalidate the recorded SHA-256.

Native multibody import retains colors, mask, silkscreen, copper and components:
432 solids and 426 work-surface entries, including the consumed proxy entry.
Source STEP: 431 solids and 425 intentional sheets. Retained only the corrected
HO 6-P housing/aperture (5236.152 mm3) in place of the short HO8 proxy, with its
original pins given the existing metal finish. No PCB-wide fuse/knit. Offline
native-STEP sandwich views retain 42 material colors.

New required `.agents/pcb-and-fdm.md` documents source/tool discovery and actual
print-tested reference parts. Linked it from AGENTS, short orientation, agent
index and Inventor how-tos. Scratch is outside Dropbox; durable native models,
source STEP, evidence and colored views are in the enclosure folder.

Six task-created TC-current assemblies were renamed through Inventor for the
Hall instrument, repaired/reopened and verified before removing retired paths.
The native rename report and six settled ledger entries record the parents.
Shared original TC files retain their names. The unused earlier 2/32 mm spacer
parts remain as corrected post-profile studies, not installed shim occurrences.

## Verification

Full native BRep checks: outward 214 leaves / 890 solids / 1367 candidate pairs;
inward 205 / 881 / 1380. All nested loaded references, features and relationships
are healthy. No unexplained new solid contacts. Expected contacts include
threads, plastic pilots, key press fits and soldered DS1 pins. The later inward
pilot-floor material removal received a targeted four-screw recheck; placements
did not change.

The original SD PCB/post contact is identical: 0.133123484 mm3, 0.011469558 mm
nominal overlap. Three inward shelf contacts (RTC 0.091099425 mm3; SD pins
0.000754672 / 0.000162207 mm3) match the original tested shelf exactly. See
`hall-current-legacy-sd-fit.json` and `hall-inward-shelf-contact-check.json`.

Final Doctor/STEP review: 1131 files, 1123 current mirrors, seven stale, one
missing, zero blockers. All task-owned affected mirrors are current. Five
baseline stale files remain: BoronProbe_2026_non-bellows, two-section-bellows-on-
bearings, sliding-assembly, TempLoggerRev1 and TempLoggerBox-v2. Two additional
stale files are owner changes in LK-OLED-insulating-standoff and TC-logger-OLED-
mount, excluded from this commit. Missing C25K22A4CU.iam predates this task.

## Ownership and recovery

No live desktop/browser access was used. Preserved unrelated owner edits.
Verified native SaveAs outputs by file existence and actual full path. Two
parent copies needed descriptor repair. A fresh unreferenced front-panel
placeholder with a failing native save was round-tripped through an external
native copy; original and outward parts were preserved.

Automatic review rejected a broad Git-selected save for insufficient ownership
proof; no bulk save ran. A read-only preflight proved four exact task-created
Hall documents matched completed fit poses, had zero views and no missing
references. Saved external native backups, then saved only those four without
dependencies. That scoped action was approved; nothing remains blocked.

Released task-acquired inspection/export documents. Two pre-existing invisible
documents (outward sleeve/head plate) remain loaded. STEP SaveAs marked metadata
dirty without design edits; only the head plate retains that flag after the
later sleeve-label save. Saved natives and mirrors are current.
See `current-layer-correction-ownership.json`.

Physical printed fit, actual module and XT60 loop remain to dry-fit. Electrical
interference was not simulated. This is a mechanical layout trial; no new STL
bundle was requested for this iteration.

Final documentation gates: `git diff --check` and strict MkDocs build pass.
The notes checker reports only its two pre-existing missing-summary findings in
`BoronProbe_2026/README.md` and `Plasma Vessel_2026/README.md`.
