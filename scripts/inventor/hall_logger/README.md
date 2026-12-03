# Hall logger Inventor scripts

These are the CAD scripts preserved at the owner's request on 2026-12-03 for
inspection and possible integration into reusable tooling. Native design lives
in `ElectronicsBox/esp32-current-logger/`; the selected fabrication files are in
[`stl/hall-current-logger-65mm/`](../../../stl/hall-current-logger-65mm/README.md).

## Current scripts

| File | Action |
| --- | --- |
| `open_top_xt60_seats.py` | **Edits** the Hall rear to 6 mm open-top M3 hex seats, checks the nut drop-in path, refreshes four STEP mirrors and exports the current rear STL |
| `check_selected_rear.py` | Reads both complete Hall assemblies and checks the rear against every physical solid; writes native fit evidence |
| `hall_panel_ops.py` | Geometry helpers for sketches, rounded profiles, native copies, body comparisons and exact-document saves |
| `hall_helpers.py` | Background COM connection and the earlier Hall assembly helpers; these remain task-specific candidates for refactoring |

Run current scripts from the PIHTI workspace with the external
`~/.venvs/pihti-dedup` environment and the `inventor`, `preview` and `step` extras.
Inventor must already be running with `PIHTI.ipj` active. No script uses screen
capture, UI input, foreground activation or browser access.

The editing script requires an explicit **scratch directory outside Dropbox**:

```powershell
& "$HOME\.venvs\pihti-dedup\Scripts\python.exe" scripts/inventor/hall_logger/open_top_xt60_seats.py --scratch (Join-Path $env:TEMP 'hall-logger-cad')
& "$HOME\.venvs\pihti-dedup\Scripts\python.exe" scripts/inventor/hall_logger/check_selected_rear.py
```

These commands are documented for reproduction, not as a required printing
step. The exported panels are already ready. Inspect target paths, current
features and hardware before reuse. They are not general enclosure generators.
In particular, the modifying script addresses named features in this Hall rear;
do not run it against another part by substituting only its filename.

Native lengths are centimetres; mesh/export coordinates and the recorded print
transforms are millimetres. The scripts preserve initial owner documents and
close only background documents acquired by the task. The legacy helpers expose
older save/cleanup routines too; use the guarded lifecycle in the current
scripts when refactoring. The main read-only fit check writes a JSON result
beside the native assembly.

## Historical task source

`history/` contains the original task scripts, including the rejected insert
posts, extended socketed front and bridged nut pockets. These snapshots explain
how the models were built and checked; **do not run the directory as a batch**.
Some scripts intentionally stop when a destination exists, assume a particular
earlier feature tree, or use scratch-relative imports and inputs. They are kept
for inspection rather than presented as maintained CLIs. The restoration script
saved its native front/rear edits before an unnecessary repeated parent save
failed; the subsequent clean reopen and export checks verified the saved state.

`history-manifest.json` records raw source hashes and hashes normalized only for
CRLF/LF line endings, so inspection works across Git checkouts. The
placement input and OLED measurements needed to understand the original
geometry are included. Trial CAD copies, caches, renders, log files and temporary
build outputs remain outside Dropbox. Historical files obtained from Git by the
scripts must be extracted outside the workspace if a stage is reproduced.

Useful refactoring targets are session/document ownership, native health checks,
appearance-preserving export, mesh verification, and open-top captive-nut
profiles. The older whole-box checks demonstrate why healthy features and a
closed STL do not establish good FDM geometry: the unsupported pocket roofs
passed those checks and were rejected in the owner's slicer review.
