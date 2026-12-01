# Duplicate Inventory Direction

Standing direction for PIHTI cleanup and staged imports.

## Principle

Prefer evidence before moving CAD. Most PIHTI junk appears to be copied files, so first do bit/hash inventory and only then decide canonical locations.

## Workflow

1. Keep trial imports in a task-specific temporary directory outside Dropbox
   until reviewed. Promote the verified durable source assets into the proper
   hardware folder; do not use the synced repository as a scratch workspace.
2. Run a read-only inventory before moving anything:

   ```powershell
   $intakeRoot = Join-Path $env:TEMP 'pihti-intake'
   & "$HOME\.venvs\pihti-dedup\Scripts\python.exe" scripts/find_duplicates.py $intakeRoot BoronProbe SampleHolder ContentCenter "Plasma Vessel" --json (Join-Path $intakeRoot 'duplicate-report.json')
   ```

3. Treat SHA-256 duplicate groups as byte-for-byte copies. These catch pure file renames as well as copied paths.
4. Treat same-name/same-size groups as likely direct copies, but confirm by hash if hashing was disabled.
5. Treat same-name/different-size groups as possible version forks. Do not delete these without opening assemblies or checking references.
6. Do not delete or move `.iam`, `.ipt`, `.idw`, `.stp`, or `.stl` files until Inventor references have been checked or a clear replacement path is documented.
7. For a cleanup commit, delete duplicate copies only after the canonical file path is chosen and noted in `.agents/` or `docs/`.

## Limitations

Hash checking will not catch parts that were opened, regenerated, redrawn, or saved again by Inventor. Those need assembly/reference review and human judgment.
