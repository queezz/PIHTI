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
| `inspect_bridge_steps.py` | Reads the owner's actual feature operations, sketches and face stations |
| `measure_xt60_bridge_source.py` | Measures the donor connector frame and exports a scratch seat section |
| `copy_xt60_bridge_steps.py` | **Edits** the rear using the complete tested donor negative, including both bridge stages; refuses an already repaired feature tree |
| `verify_bridge_layers.py` | Offline fine tessellation and 14 section comparisons against the donor; writes a scratch candidate STL and diagram |
| `review_bridge_gcode.py` | Offline before/after path review, including whether nearly closed perimeter paths touch the previous layer |
| `render_selected_prints.py` | Regenerates selected print views from STL files whose hashes match the current export manifest |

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

The bridge analysis scripts additionally need the small declared analysis set:

```powershell
& "$HOME\.venvs\pihti-dedup\Scripts\python.exe" -m pip install -r scripts/inventor/hall_logger/requirements-analysis.txt
```

The bridge copy is a one-time repair of the pre-edit feature tree, not a general
generator. Its source/target component frames are measured, not hardcoded as a
guessed rotation. The offline comparison uses `fc72050` as the failed-mesh
baseline and the clipped donor section from the measurement script. The initial
native-copy stage and subsequent offline evidence are separate so a failed
verification does not silently publish a print STL.

**OrcaSlicer remains the primary printing workflow.** The stored Prusa console
paths are an independent diagnostic and retain their bridge-anchor warning.
Complete agentic work with CAD and digital checks. Physical test printing is
final owner/operator validation; later results are additional data points for
subsequent revisions, not a required agent step. The owner deferred that trial.
See the dedicated
[CAD and FDM guide](../../../docs/contributor/cad-fdm.md).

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
