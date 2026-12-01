# Selected 65 mm Hall current logger

## Decision

The owner chose the 65 mm inward-sensor version: "Let's go with 65mm one."
Continue from `ElectronicsBox/esp32-current-logger/Hall-current-inward-trial.iam`.
Keep its existing verified native path and retain the 95 mm outward design as
an alternative. Selection does not claim a manufactured or print-tested part.

## Changed

Updated the folder README, the two build records, per-file sidecars, open
directions and changelog. Designated the selected assembly as the catalog main
assembly/cover through the viewer's metadata route; cleared those flags on the
older shared TC display assembly while preserving its other metadata and prose.
No native CAD or geometry edits, exports, live UI access or Inventor opens.

## Verification and next

Use the saved fit/Doctor/STEP evidence from the preceding correction log.
The viewer metadata routes returned success; selected flags and preservation of
the older sidecar's prose were verified. SHA-256 of the selected, outward and
original TC top assemblies was unchanged. The whitespace gate and strict MkDocs
build pass. Notes check reports only the two pre-existing missing-summary
findings in `BoronProbe_2026/README.md` and `Plasma Vessel_2026/README.md`.
Physical dry-fit of the selected design remains the next hardware check.
