# Directions

Forward-looking work only. Move completed outcomes to `CHANGELOG.md` and keep
session evidence in `log/`.

## Thesis configurations

- Mizuno's Growth and Measurement poses need two positional representations
  in `bellows-probe/sliding-assembly-monotaro.iam` (bellows sums 581.94 and
  366.80); owner's file, owner's call. Measure the boron head (Ø35.09 in CAD)
  against the GV70 bore (Ø35.00).
- Open for the owner: a real ICF70 viewport model, what closes the vessel's
  North port, and whether the CF150 gate valve returns (then a 65 mm nipple or
  a CF34 extension of at least 39.5 mm). Details in
  `thesis-configurations/README.md`.

## h-BN target mount (e)

- Measure the narrowest bore (reducer, gasket, cross arm) and a received
  M3 button screw head; record them in `hbn-target-mount/README.md`.
- Still open as drawn: pocket depth 2.5, stud M4 × 30 or × 35.

## Hall current logger

- Continue from the selected **65 mm inward** design:
  `ElectronicsBox/esp32-current-logger/Hall-current-simple-oled.iam`
  with the owner's original OLED insert (selection updated 2026-12-03).
  The native PCB-front and 95 mm outward boxes are alternatives. Completed CAD
  and digital checks are in the folder README.
- Dry-fit the new printed parts against the actual boards, display and XT60
  loop. Selection is recorded; physical print/assembly fit remains to verify.
  Use `stl/hall-current-logger-65mm/` for the selected 21-piece print set.
  Keep the revised RTC orientation; normal operation uses J1 LOGGER. The SD
  reference now has a directly soldered XH header with 1 mm clipped tails;
  check its 2.50/2.54 mm lead/pad fit and actual cable bends physically.
- The repaired rear includes the donor's real 0.6/0.3 mm bridge stages. The owner
  deferred the actual Orca/physical trial for later. Test printing is final
  owner/operator validation, not a required agentic design step. A later print
  result is an additional data point for a subsequent revision.

## Dedup viewer — next review slice

- **Dedicated catalog functionality/performance review requested 2026-11-19.**
  Start with native PLD parts failing to load interactive 3D despite existing
  STEP mirrors. Reproduce through the actual browser controls and API, then
  review mesh generation, cache invalidation, responsiveness, Doctor and
  background-export failures. Scope and acceptance checks:
  [catalog-review-next.md](catalog-review-next.md).

- Which of the two temperature-controller folders is the live one,
  `ElectronicsBox/TempController` or `ElectronicsBox/TempController-v2`? They
  share 22 byte-identical files and differ in 63 — awaiting the owner.
  Stakes: until this is known the 22 identical copies cannot be quarantined
  and the Body.ipt collisions in both trees stay on the Doctor page.
  Recommendation: `TempController-v2` is the newer tree (fan, LRS-150 supply,
  thermocouple socket) and looks like the one that was built; keep it.
  Safe default: nothing is removed; both trees stay as they are.
- **Collapse vendor import bundles.** The 49 generic names live in 11 STEP
  import folders. Doctor should show each bundle as one item with the
  re-import instruction (import the vendor STEP as a single named part) and a
  "vendor import, leave alone" disposition, instead of 49 single renames.
  Prepare short role-based name suggestions per bundle for the owner to
  confirm (owner, 2026-09-24: "shorter meaningful names are better").
- Laptop and phone layouts are deferred by owner decision 2026-09-24: the
  viewer targets a desktop window beside Inventor (about 1400–2560px wide),
  with one safety fold below 1200px.

- **DXF has no preview.** 0.6.0 covers STL, STEP, 3MF, and DWG; the six
  scanner-visible `.dxf` files still show the neutral placeholder. A DXF is a
  text vector format with no embedded raster, so unlike DWG there is nothing to
  unpack — it would need an actual 2D renderer (`ezdxf` plus a matplotlib or
  Pillow backend). Decide whether six files justify a third rendering path.
- Partly done in 0.3.0: per-file metadata sidecars (`<cad filename>.md`) now
  record intent next to the CAD file. Still open is the *review* disposition —
  a per-group record of `canonical` / `keep-both` / `needs-inventor` /
  `package-baggage` keyed to a stable group signature, which the duplicate
  screen can read back.
- Show an existing sidecar's status and tags in the duplicate rows and catalog
  tiles, so a reviewed file is visibly reviewed without opening its page. The
  0.4.0 folder-note excerpt does this for folders; files are still open.
- Done in 0.4.0: filename collisions are linked to a machine-read “where used”
  answer. `src/pihti_dedup/whereused.py` scans the embedded UTF-16LE reference
  strings, the part page lists the referring documents, and a rename records
  them in the ledger. Still open is confirming that read against Inventor's own
  Design Assistant on a sample, and surfacing where-used counts on the duplicate
  rows so a collision can be triaged without opening each member.
- Renames recorded in `.agents/rename-ledger.jsonl` stay unsettled until every
  referring assembly has been opened and repointed. Work the `/renames` page
  down to zero unsettled entries before the next submission review.
- Decide whether same-stem/different-extension families belong in the main review
  UI or a separate related-artifacts view.
- Add an “open containing folder” action only with a strict localhost boundary
  and a test proving requests cannot escape the configured workspace.

Implemented architecture and baseline: `dedup-viewer-design.md` and
`log/2026-08-05-pr-orientation-and-dedup-viewer.md`.

## Resolve submitted reference gaps with the recovered native evidence

- Recover the missing dependency package for C70TCK2MBGA.iam
  (ICF70FLMG4MBA.ipt, WTCK2MB.iam), C25K22A4CU.iam
  (ICF70F 1個付き 19穴.ipt, W5K22A4CU.iam), and
  BoronProbe_2026_non-bellows.iam (ICF70-34-hole.ipt). These filenames never
  entered available Git history; use source/vendor submission evidence rather
  than a same-looking replacement. Exit: native saved/reopened references resolve
  with reviewed geometry.
- Repair or explicitly classify the historical BoronProbe_5_disassembled.idw:
  a0c5bbe moved it byte-for-byte while renaming its exploded assembly and deleting
  its old main assembly. Exit: both direct drawing links verified under PIHTI.ipj;
  preserve the surviving PDF.
- Verify the two unresolved UFC-152 links in gate_valve_assembly.iam and
  Plasma-vacuum-vessel-152IC-cross-L255p8.iam through Inventor against the
  documented consolidation survivor. Exit: native references resolve after
  save/reopen and reviewed revision/geometry is retained.
- Before another student CAD merge, follow submission-intake.md. Evidence and
  attribution: submission-reference-audit.json and
  log/2026-10-08-student-merge-reference-investigation.md.

## Submission curation

- Open the three `bellows/*.iam` assemblies in Inventor and identify the primary
  assembly before pruning the PR #2 package.
- Decide whether `_2026` assemblies are intentionally self-contained snapshots or
  should consume canonical shared parts from `ContentCenter/` and established
  system folders.
- Review same-name/different-content component groups before choosing a canonical
  path, especially `ICF70_to_KF40.ipt`, `UFC-152.ipt`, and generic imported names
  such as `Body.ipt`.

## Documentation

- Capture PR #3's useful non-rotating-system figures and explanation in durable
  repository documentation rather than leaving the only explanation in the PR.
- Add a short submission-manifest convention: primary assembly, project file,
  new parts, reused parts, exports, and one overview image.
- Keep `INDEX.md` navigational. A folder `README.md` is now the folder-note
  surface as of 0.4.0: saving one through the viewer strips the generator marker
  so `scripts/generate_readmes.py` leaves it alone from then on. Broader design
  intent still belongs in `docs/`.

## Release/version policy

PIHTI remains an unversioned engineering archive. `pihti-dedup` has its own tool
version because it is installable; that version does not label CAD. Before
publishing a stable fabrication snapshot, define what constitutes a release and
where immutable release artifacts live.
