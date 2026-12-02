# Hall panel options, captive keys and XT60 inserts

The owner requested a useful XT60 seat and captive fastening after printing the
65 mm sleeve, a separate front for the original simple OLED mount while waiting
for the new PCB, and PCB-front buttons that cannot fall out. The owner selected
the repository's M3 × 5 insert.

Changed the selected rear panel/module to a 1 mm recessed actual XT60 flange
outline, supported rounded-square insert posts and two M3 × 20 button-head
screws. The 4.6 × 5.2 mm receiving bores follow the earlier repository insert
trial. Inserts install from the inside, behind the connector plastic, leaving
0.5 mm axial clearance and 3.9 mm screw engagement. Outer bounds, panel fixings
and the already printed sleeve are unchanged. The outward 95 mm option remains.

Added `LK-Hall-captive-key.ipt` and rear counterbores to the selected PCB front.
The three caps have hollow skirts and 14.6 mm rear flanges captured by panel
shoulders, with 0.2 mm outward float. The original switch contact position and
shared TC key are preserved. Caps stand 0.8 mm proud. Removed the exposed unused
`Bezel capture seat rear profile` sketch, with zero solid differences both ways.
All changed part sketches are consumed and hidden.

Added `LK-Hall-simple-oled-front-panel.ipt`,
`Hall-simple-oled-display-module.iam` and `Hall-current-simple-oled.iam`.
Reused the actual `oled-screen-mount.ipt`, corrected OLED, four M2 screws and
existing surround in their original relative placements. The new front retains
the printed sleeve's exact outside interface; its continuous center replaces
the obsolete PCB openings. Its centered 30 mm aperture, 36.4 mm flange pocket
and 32.4 mm intermediate-shoulder pocket fit the original stepped mount. The
front-PCB option remains a separate assembly choice.

Verification is saved in the four `hall-*-check.json` design/fit records and
`hall-panel-print-source-check.json` under `ElectronicsBox/esp32-current-logger/`.
Full-box native solid checks found only intentional insert interference,
existing direct-plastic screw engagement and the unchanged 0.28818 mm³ switch
socket contact. The new OLED shoulder was corrected and retested to zero
intersection. Caps clear the panel at rest and 0.25/0.4 mm inward travel, touch
the retaining shoulder at 0.2 mm outward travel and intersect it at 0.3 mm,
demonstrating positive capture. Loaded references, features and relationships
were healthy. New printed parts still need physical dry fits.

The replacement kit is `stl/hall-current-logger-panel-revision/`: revised rear,
PCB front, captive cap, simple-OLED front and fresh exports of the existing OLED
mount/surround. All six STL files independently reload closed, consistently
wound and bed-oriented; bounds and volumes agree with native geometry.
Four revised parts use 0.025 mm/5° STEP tessellation. Open Cascade skipped one
valid curved face on the original OLED mount, even after topology-only healing;
the native Inventor STL translator exported both unchanged OLED parts instead.
Those closed meshes agree with native volume within 0.01%. The previous mount
STL had a different volume, so it was not substituted for the current source.
The manifest records this exception and the actual translator options.

Offline STEP renders preserve colors and show the complete simple-OLED box,
both front modules and inside XT60 fastening. No live desktop/browser access.
Scratch files stayed outside Dropbox. The initial background document snapshot
was empty; all 173 task-acquired background documents were released, discarding
only automatic inspection/export updates after intentional changes were saved.
The final native STL export also left no acquired documents open.

Doctor was reviewed before and after: baseline 985 current / 149 stale / one
missing; final 991 current / 147 stale / one missing, zero blockers, out of 1139
native files. All nine affected native STEP mirrors are current. The unrelated
missing file is `BoronProbe_2026/parts/C25K22A4CU.iam`; the stale inventory is
pre-existing saved-work context. A read-only duplicate inventory covered the
three enclosure families before edits: 185 files, one hash-duplicate group and
four same-name/different-size groups; no archive cleanup was performed.

Whitespace and strict MkDocs build pass. Notes check retains the two existing
missing-summary findings in BoronProbe_2026 and Plasma Vessel_2026. Final Git
checks are recorded with the commit. No push.
