# Select the original OLED insert and printable XT60 nut seats

The owner selected his exact existing printed OLED insert while waiting for
the front PCB, rejected the extended socketed screen front, requested one
unambiguous print folder and asked to preserve the Python CAD scripts.

Restored the matching front geometry from `0616daa` through Inventor into
`LK-Hall-original-insert-front-panel.ipt` and
`Hall-original-insert-display-module.iam`, then selected it in
`Hall-current-simple-oled.iam`. Zero native solid differences in both directions
prove the panel matches that revision. The original insert, surround and printed
sleeve hashes are unchanged. The Hall-only OLED reference has the proven 21 × 23
mm holes and full-length male pins. Its four original M2 × 4 screws remain.

Measured the owner's Temperature Controller: its XT60 uses the two
`M3x8-countersunk.ipt` occurrences `UNI 5933 M3 x 8:1` and `:4`. Transferred their
exact poses relative to the connector into the Hall rear. The 8 mm countersunk
length includes the head. Both screws engage the entire 2.4 mm M3 nut thickness.

The owner identified unsupported ring bridges in the initial roofed nut seats
in his slicer. Removed the roofs and side-loading slots. The final open-top hex
pockets are 6 mm across flats, giving 0.25 mm per-flat clearance for the modeled
5.5 mm nuts. They are 2.6 mm deep, with a 0.6 mm front bearing land; the holders
project 3.2 mm inside. The inner relief prevents thin ligaments at the connector.
Nuts drop in from inside. All twelve native insertion samples are clear. The
rear STL was replaced at its final path and the owner was told to reload it.

`stl/hall-current-logger-65mm/` is now the single selected kit: 21 pieces from 12
STLs, including exact existing insert/surround meshes if another copy is needed.
The front and rear panels retain the familiar `hall65-front-panel.stl` and
`hall65-rear-panel.stl` names. Removed the obsolete oled-fronts and panel-revision
folders and the old PCB keys/spacers at the owner's explicit request. No nested
variant folder remains. The unrelated prototype holder folder is retained.
The read-only duplicate inventory scanned 182 files; the logical OLE STL-name
check scanned 1175 native documents with no matching references or read errors
before moving/removing exports. Their earlier snapshots survive in Git.

Complete-box checks pass. The original surround/insert nominal grip contact is
identical to the owner's fit fixture: relative pose differs by only 2.8e-17 and
both overlap volumes are 57.256 mm³. It is preserved rather than redesigned.
The four tiny screw/PCB rim contacts match the previously recorded 0.0204–0.0286
mm³ range; other contacts are intended cosmetic screw/nut engagement. Full-length
OLED pins clear the box. The final open-top rear has no solid collisions against
either complete enclosure. Native health and six selected-source STEP mirrors
were checked, then the four affected rear/parent mirrors were refreshed again.

The current modifying and read-only checking scripts are in
`scripts/inventor/hall_logger/`, with their shared helpers and 19 historical source
snapshots/inputs. The guide distinguishes current entry points from task history;
trial CAD, logs, caches and temporary renders remain outside Dropbox. Initial
Inventor background documents were empty; all task-acquired documents were
released after each operation. No screen, keyboard, mouse or browser access.

The selected manifest verifies all twelve mesh hashes. Original common-part
exports retain their export-time source hashes; three source files were resaved
before this task and their present hashes are recorded separately. The printed
sleeve and the selected panel/insert sources are explicitly verified. Native
checks do not establish physical printed tolerance; the owner is doing the dry fit.

Final gates: 545 tests passed; required Ruff check and strict MkDocs build
passed. All 21 preserved Python scripts compile, and normalized snapshot hashes
match their recorded source. Notes check has only the two pre-existing missing
summaries in `BoronProbe_2026/README.md` and `Plasma Vessel_2026/README.md`.
Doctor finishes at 1005 current, 147 pre-existing stale and one pre-existing
missing mirror (`BoronProbe_2026/parts/C25K22A4CU.iam`), with zero blockers out of
1153 native files. The selected-source mirrors are current; final print/source
hashes and the absence of remaining task background documents are verified.

The owner's unrelated
`3D-printing/modular-sensor-box/sensor-box-upper-mount-spacer.3mf` edit remains
untouched. Final gate results accompany the local commits; no push.
