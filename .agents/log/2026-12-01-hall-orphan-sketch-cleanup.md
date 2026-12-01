# Remove the Hall shelf's orphaned MAX sketch

The owner found visible, unused Sketch7 after the MAX mounting features had been
removed. Deleted the sketch rather than hiding it. Its consumed status was false
and its dependent collection was empty. The shelf's remaining Sketch1, Sketch3,
Sketch6 and Sketch8 are consumed and hidden; they still drive live features.

The task-created inward head plate and shortened SD header were also checked:
every sketch is consumed and hidden. Added the consumer/visibility cleanup check
to `.agents/inventor-how-tos.md`; healthy feature flags alone missed this defect.

Saved only `ElectronicsBox/esp32-current-logger/LK-Hall-inward-shelf.ipt` with
`Save2(False)`. Preserved its visible owner window and all other open/unsaved
documents. The target was initially dirty from sketch display/update state;
native differences between its live and saved solid were zero in both directions.
Before/after sketch deletion, both native solid differences are also zero.
Features, references and loaded referring assemblies are healthy. No parent
assembly or shared dependency was saved. Task-owned inspection copies were closed.

Refreshed the shelf STEP mirror and print-kit provenance. All 13 STL hashes are
unchanged, so the existing print meshes remain valid. The new native hash and
zero-volume proof are in `hall-sketch-cleanup-check.json`; build/native records
and the print manifest link it. Existing build/render evidence remains historical.

Read-only duplicate inventory: 97 files, no hash or same-name groups. Doctor
baseline on entry was 986 current / 146 stale / one missing / zero blockers,
following many owner resaves between turns. The shelf mirror is current after
cleanup and that baseline is unchanged. Exact pre-existing stale/missing paths
are recorded in the cleanup JSON. Those owner changes remain outside this commit.

No live desktop/browser inspection or input was used. Scratch stayed outside
Dropbox. Native geometry and source/STL hash checks pass; whitespace and strict
documentation gates pass. Notes check retains only its two existing missing-summary
findings in BoronProbe_2026 and Plasma Vessel_2026.
