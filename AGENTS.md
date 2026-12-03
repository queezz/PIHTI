# AGENTS.md

PIHTI is the curated Autodesk Inventor hardware archive for the PIHTI plasma
system and its probes, vessels, fixtures, electronics, and fabrication outputs.
The repository root is the Inventor workspace; `PIHTI.ipj` is the active project.

Fleet context lives in `C:\Users\queezz\Dropbox\20-Code\fleet`: read its
`RULES.md` and `MAP.md` after the PIHTI-specific files below. Fleet context does
not replace this repository's rules.

## Environment

CAD work does not require Python. The existing documentation commands use the
external `~/.venvs/mkdocs` environment documented in `README.md`.

Keep scratch trial imports, builds and verification renders outside Dropbox.
Promote finished native files, their required source assets and durable evidence
into the repository's designated folders. Link those durable paths at handoff.

PIHTI-specific duplicate tooling uses `~/.venvs/pihti-dedup`; never create a
venv in this Dropbox repository. Do not use `~/.venvs/pihti`: that environment
belongs to the separate pihtivacuum application. Install or refresh this project
from the repository root with:

```powershell
& "$HOME\.venvs\pihti-dedup\Scripts\python.exe" -m pip install -e ".[dev,preview,step,inventor,simulation]"
```

`preview` and `step` are the optional geometry-preview extras. Without them the
tool still runs and STL/STEP/3MF files fall back to the placeholder image, and
the tests that need them skip rather than fail. `inventor` (`comtypes`,
Windows only) lets a rename repair its referring assemblies through the running
Inventor session; tests never reach a real session.

Launch the viewer with `lab pihti`. The shared service declaration lives in the
sibling `20-Code/lab-cli` registry; this machine maps its logical `drawings`
root privately through lab-cli config.

Current gates:

- `& "$HOME\.venvs\pihti-dedup\Scripts\python.exe" -m pytest -q -p
  no:cacheprovider --basetemp "$env:LOCALAPPDATA\Temp\pihti-dedup-pytest"`
- `& "$HOME\.venvs\pihti-dedup\Scripts\python.exe" -m ruff check src tests
  scripts/find_duplicates.py`
- `git diff --check`
- `~/.venvs/mkdocs/Scripts/mkdocs.exe build --strict` when published docs or
  `mkdocs.yml` change and that environment is available
- a read-only duplicate inventory before any CAD cleanup or staged import

## Read first

1. `README_SHORT.md` — cold-start route and current boundary summary
2. `README.md`
3. `.agents/README.md`
4. the newest `.agents/log/` entry, when present
5. `.agents/duplicate-inventory-direction.md`
6. fleet `RULES.md` and `MAP.md`

Do not infer house rules from a sibling application's appearance or from an old
session. Follow this repository's files first, then the live fleet rules. The
fleet documents are linked context; do not copy their full policy into PIHTI.

Use `.agents/REPOSITORY_MAP.md` for the folder/boundary map and
`.agents/directions.md` for open work. When queezz narrates what a folder or
assembly is while browsing the viewer, follow `.agents/visual-pass.md`: his
words go into folder notes and file sidecars, nothing is inferred, and
`pihti-dedup notes check .` gates the result. Shipped milestones belong in
`.agents/CHANGELOG.md`; session evidence belongs in `.agents/log/`.

Before native Inventor assembly editing or COM automation, read
`.agents/inventor-how-tos.md` for verified recipes and known failure modes.
Its part-specific dimensions and face indices are examples to remeasure,
not defaults to apply to an edited model.

Before PCB imports or enclosure changes, read `.agents/pcb-and-fdm.md`.
For printed parts also read `docs/contributor/cad-fdm.md`. Preserve the owner's
manufacturing features and verify the digital layer transitions. OrcaSlicer is
the owner's normal slicer. Physical test printing is final validation, outside
agentic design; later print results are additional data for a subsequent revision.
Find the owning Fleet repository and its existing export tools before making
geometry. Preserve KiCad colors, solder mask, silkscreen and separate component
bodies. Start FDM variants from the owner's manually drawn, print-tested parts:
rounded-square sandwich posts with panel screw stations, tapered PCB boss roots,
and the proven panel/retainer interfaces. Center controls on the final panel;
do not append blank padding or substitute generic round posts. Review the full
sandwich and both removable panels, not just an isolated added layer.

Every CAD task includes a proactive review of the catalog's Doctor and STEP
mirror findings. Inspect the affected files and their referring assemblies
before editing; check loaded reference and feature/relationship health before
the final native save. Refresh Doctor after saving, and review it again before
publishing exports or committing. Resolve findings introduced or exposed by
the affected work; record unrelated pre-existing issues with their evidence.
Investigate scanner false positives rather than hiding them or creating dummy
replacement parts. Documentation-only tasks use saved evidence and do not
require opening Inventor.

## Invariants

- Open `PIHTI.ipj` before opening Inventor assemblies or parts.
- For Inventor automation, record which documents are already loaded before opening files.
  In a finally block, release invisible opens acquired by the task and close
  task-owned documents once saved or verified clean, including on error.
  Close parents before dependencies. Preserve visible documents, pre-existing
  documents, and unsaved edits. Check for remaining task-owned background
  documents before reporting completion.
- The project workspace is `.` and `UsingUniqueFilenames` is `Yes`. Treat a
  repeated CAD filename anywhere in the workspace as an Inventor-resolution
  concern even when the files differ.
- Do not rename or move `.iam`, `.ipt`, `.idw`, `.ipn`, `.stp`, or `.stl` files
  outside Inventor until assembly references have been checked.
- SHA-256 or Git-blob equality proves byte identity only. A different hash may
  mean a real revision, an Inventor resave, or unrelated geometry with a reused
  filename.
- Duplicate tooling proposes and records evidence; it does not silently choose
  the canonical file or rewrite Inventor references. The one reference rewrite
  it performs, repairing referring assemblies after a rename, runs only through
  a running Inventor session, only on explicit confirmation, only on assemblies
  whose reference resolved to the renamed file, and is recorded in the rename
  ledger.
- Version numbers in `pyproject.toml` and `src/pihti_dedup/__init__.py` describe
  the dedup tool only; they are not versions of the PIHTI CAD archive.
- `OldVersions/`, `_site/`, caches (including the machine-local root for the
  inventory, previews, and meshes, `%LOCALAPPDATA%\pihti-dedup\<workspace-id>\`
  or the folder named by `PIHTI_DEDUP_CACHE_ROOT`), the STEP mirror (the sibling folder
  `PIHTI-step` beside the workspace, or the folder named by
  `PIHTI_DEDUP_STEP_MIRROR`), lock files, local staging, Pack-and-Go logs,
  vendor `Design Data/`, and vendor `Templates/` are not curated source.
- Keep machine-specific paths and student workstation paths out of portable
  documentation and committed manifests.
- Preserve fabrication exports when they are the only surviving artifact, even
  if the native Inventor source is missing.

## Commits and handoffs

Follow `.agents/commit-culture.md`: deliberate path staging, a short imperative
title, a version in the title when the commit earns a bump, and a final
`agent: <name>` trailer for agent-authored commits. Never add `Co-Authored-By`.

After meaningful work, write `.agents/log/YYYY-MM-DD-<kebab>.md` with goal,
decisions, changed paths, verification, and next steps.
