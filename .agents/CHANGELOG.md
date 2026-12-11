# PIHTI Change History

Shipped archive milestones only. PIHTI does not yet have a formal release/version
contract, so entries are dated rather than assigned software versions. Git history
remains authoritative for exact file changes.

## 2026-12-11

- h-BN mount (e) rounded after the owner's review:
  - Every dimension on the shop drawing is a whole millimetre unless a fit
    needs a half.
  - Only ⊥0.2 B keeps a tolerance; values set at assembly are references.
  - The floor grooves, the block's back-face groove, the pipe's end slits
    and the retainer's vent window are gone: flat gaps in vacuum need no
    vent, only dead threads do. The drill positions are
    now dimensioned.
  - Block 51 × 20 with a 31 × 4.5 channel; strap 20 × 9; retainer cut
    5 × 1.5; pipe 64; depth (73) set at assembly.
  - T moved 0.02 along the beam line. The mount sweeps Ø30.5, and the beam
    still clears the scan.
  - 03 may be a solid rod of any stock diameter from Ø6; the 02 pocket
    follows it. The M4 drill now runs 16 deep, through the thread's vent
    hole. 工作室 hands 02 and 03 over unwelded; Kuzmin tacks them himself.

## 2026-12-10

- Started `thesis-configurations/`: one named assembly per student thesis.
  `PIHTI-Suzuki-B4-2026.iam` and `PIHTI-Kawabata-M2-2026.iam` follow the rig
  of 10 December: no bellows stage and no CF150 gate valve, the 114 mm nipple,
  the bypass tee on the GV70, the PALP in the O-ring seal, and the ICF70 cross
  on the West reducer with mount (e) and the beam window on its side ports.
  Positional representations PDP and PLD; STEP copies per representation in
  the mirror. The h-BN station notes now use the room compass.
  `PIHTI-Mizuno-M2-2026.iam` keeps the MonotaRO bellows stage on the same rig,
  with Retracted and Full insertion representations.
- h-BN mount shop drawing QC: collisions cleared, materials stated as SUS (the
  angle block is now SUS), stock, standards and methods left to the shop, and
  the mount placed on a cross side port.

- Modelled the removable h-BN target mount (e) for the ICF70 diagnostic cross
  in `hbn-target-mount/`: native parts, assembly, a fit check in the cross with
  the PALP probe, a six-sheet JIS A4 shop drawing
  (`Drawings-PDFs/HBN-mount-A4-JIS.pdf`) and wire-cut DXFs written from the
  part faces. Added a shared NW40 blank, an M4 × 30 stud and an M4 thin nut
  to `ContentCenter/`. The beam check found the strap-screw heads clipping the
  end of the scan at t1.5; strap 05 and retainer 06 are now t1.0, which clears
  it with both head models. Retainer 06 is two off, on both block faces, and
  the slab is 30 × 17.5 × 5 (renamed `hbn-slab-30x17.5x5.ipt`).

## 2026-12-03

- Copied the Hall rear's omitted 0.6/0.3 mm bridge stages from the tested
  TempController seat and verified its exported layer geometry and paths.
  Added a dedicated CAD/FDM guide and updated Inventor how-tos. Recorded Orca
  as the normal slicer and physical test printing as separate final validation,
  with later print results providing additional data for subsequent revisions.

- Selected the owner's original OLED insert front for the 65 mm Hall logger.
  Matched the XT60's M3 × 8 countersunk screws to the Temperature Controller;
  replaced bridged nut-pocket roofs with open-top 6 mm hex seats. Consolidated
  selected prints in `stl/hall-current-logger-65mm/` and removed superseded print
  variants at the owner's request. Preserved CAD automation sources for inspection.

- Corrected both Hall OLED fronts: the simple panel now has four integral screw
  supports, and the PCB front models its female socket plus male header with a
  separate printed bezel, longer supports and screws. Preserved the printed
  sleeve, checked both complete boxes and refreshed the seven-file panel print kit
  under `stl/hall-current-logger-oled-fronts/`.
- Replaced the Hall rear's long heat-insert posts with 4 mm side-loading M3 nut
  holders and M3 × 10 screws. Raised the socketed front's captive button faces
  0.8 mm above its bezel; checked nut loading and cap travel in both full boxes.

## 2026-12-02

- Added an alternative complete Hall logger assembly using the owner's original
  simple OLED mount and surround. Added captive flanged keys to the PCB-front
  option and replaced the selected rear XT60's loose nuts with M3 × 5 heat-set
  inserts and a recessed flange seat. Preserved the already printed sleeve;
  six verified replacement/optional STL files and fit notes are in
  `stl/hall-current-logger-panel-revision/`.

## 2026-12-01

- Added a simple open prototype holder for the original ESP32 breakout and Hall
  head: one 95 × 130 mm plate, eight tapered standoffs, native assembly and
  verified print STL under `stl/hall-breakout-prototype/`.

- Removed the orphaned MAX mounting sketch from the Hall shelf. Verified that
  the solid and printable STL are unchanged and refreshed their provenance.

- Cleared the selected 65 mm Hall logger's working XH plug by rotating and
  relocating the RTC with its tested tapered mounts. Removed unused MAX
  mounts, added a Hall-only direct-XH SD reference, and prepared the complete
  oriented print kit under `stl/hall-current-logger-65mm/`.

- Selected the 65 mm inward Hall current logger as the main design. Retained
  the verified native assembly path and the 95 mm outward comparison version.

- Reworked the full Hall current logger sandwich around the owner's tested
  rounded rectangular posts, tapered PCB bosses and TempController XT60 seat.
  Centered the controls, removed the weather opening and redundant shims,
  made the feet follow the case edges, and retained the colored KiCad PCB.
  Saved a compact 95 mm outward version and a separate 65 mm inward trial
  with the RTC and its mounting pattern shifted together.

- Added the current head as another plate-and-spacer layer in the TC logger
  sandwich, with an outward sensor and rear XT60 input. Widened the whole sleeve
  and panel wings, retained the working display, and converted the head reference
  into real solids. Native fit and Doctor checks pass; STEP mirrors refreshed.

## 2026-11-27

- Added the four bolted OLED standoffs and soldered DS1 header to the TC display module. Included both flat-ended spacer lengths and a measured mounting section.

- Extended the TC display sleeve by 3.29 mm and restored full contact between the original red retainer and the flat, face-down printed panel. Added the sleeve and ring to the display print kit.

- Rebuilt the TC logger fit assembly around constrained service modules and a reusable bolted tie rod. Installed the native OLED and the KiCad board solids, revised the face for face-down FDM and saved the display-side Home view.

- Added a replacement Rev A display face and three keys inside the TC logger’s
  original sleeve. The fit assembly includes the existing sandwich and rear
  panel, with print meshes and a front and three-quarter preview.

## 2026-11-26

- Added the upright ESP32 current logger, with a removable three-button OLED face,
  an internal aluminium Hall-sensor compartment and four print models.

## 2026-11-25

- Balanced the small fabrication views and consolidated the bellows set into
  one workshop PDF at `bellows-probe/Bellows-Monotaro-A4-JIS.pdf`.

- Added the installed MonotaRO apparatus plan and vacuum-path section to
  sheet 02. The probe now rotates at fixed depth in the assembled stage.
  Standardized the compact title block and workshop line weights on all 23 sheets.

## 2026-11-24

- Shipped `pihti-dedup` 0.37.2: workshop PDF thinning can include shaded
  Inventor sheets while preserving their separate image objects.

- Expanded the MonotaRO bellows-stage drawing set to 23 sheets with native
  wheel-end and vessel-end sections, under-table support fastening, and rear
  nut mounting with its keeper removed. Kept fabrication numbers 04–18 stable,
  refreshed the assembly index and purchasing references, and regenerated both PDFs.

## 2026-11-21

- Integrated Kawabata's screen-membrane intake under `PIHTI.ipj`: unique names,
  repaired native references, shared M3×8 fastener, catalog navigation and six
  STEP copies. Removed the submission project and Pack-and-Go baggage; saved
  native dependency, duplicate and geometry evidence alongside the handoff.

- Added the Echelle grating-support dimensional mockup as a four-plate
  Inventor assembly: roof with opening, upright front bottom plate and two profiled
  side plates. Shared stock and envelope parameters drive all three part
  types. Approximate photo dimensions and the unchanged original prototype
  are documented beside the assembly. Corrected the initial false floor and
  beveled roof ends: the window plate has square stock edges, with matching
  side profiles and open space underneath. Removed the side toes and extended
  the window plate about 5 mm to meet the straight side cuts.

## 2026-11-19

- Shipped `pihti-dedup` 0.37.1: Doctor and STEP mirror reference scans
  reassemble logical OLE streams before extracting filenames. Non-contiguous
  Inventor storage sectors no longer invent missing sleeve or washer names.
  Real missing names remain reported; damaged containers report scan errors.
- CAD work now requires proactive Doctor review before final saves and
  exports, with a refreshed saved-file check afterward. Documentation-only
  work does not open Inventor.

## 2026-11-17

- The bellows set now draws the flange clamps: two halves, each on its own
  sheet as a mid-thickness section, and the clamp is an assembly in the
  model. The feet have ±1.5 mm guide slots for rail spacing and M6
  clearances; the middle foot's pocket is gone. Screws match the clamp
  threads (M6 × 20, M8 × 35) and the basket is the complete buy list.
  Balloon leaders start at the circle edge, and the lead-screw flat reads
  square.

- Renumbered the bellows shop set so the drawing number is the page number:
  balloon 04 is page 4, and cross-references read "No. 10". The `BP-MON`
  prefix is gone. The parts sheet lists each subassembly's parts under its
  name, and every part sheet's Qty says where the part goes. The set names
  Kuzmin and 工作室 instead of "owner" and "shop".

- The bellows shop set now opens with a parts sheet. Ballooned isometrics
  number every part to manufacture by its drawing number, with a parts table.
  The sourcing list moved to the back as an owner reference.

- Reworked the bellows table plate as a broken view, with the rail hole pitch
  and pattern dimensions shown explicitly. Thinned the colour isometric edges
  and cleared the annotation overlaps an automated check found.

- Shipped `pihti-dedup` 0.37.0: `pdf-strokes` thins the line widths of an
  Inventor PDF export on chosen pages and writes a new file. It refuses image
  pages, unknown widths and PDFs Inventor did not write, and writes nothing on
  refusal. It reproduces the bellows shop PDF byte for byte.

## 2026-11-16

- Annotated the bellows shop drawing for machining. It now has native section
  labels, axes in sections and patterns, and dimensions in place of prose on
  the thrust block, nut saddle, lead screw and middle foot. The lead screw is
  a broken view, and each title block carries the part name.

- Archived the Monotaro bellows drive and machining review drawings, metric JIS
  Inventor templates, logger enclosure updates, and the Hayashi optics setup.

- Shipped `pihti-dedup` 0.36.0: explicitly export the saved Inventor assembly
  model states as separate STEP copies and open them by name in the viewer.
  Export failure notices link back to the file even if its prior mirror is current.

- Shipped `pihti-dedup` 0.35.2: show STEP preview preparation and download
  stages with elapsed time, and give failed loads a clear message and Retry.

- Shipped `pihti-dedup` 0.35.1: start large STEP assemblies at a practical
  preview tolerance so slow fine tessellation cannot stall the first pass.
  Mark historical export skips as neutral and show when a later export succeeded.

## 2026-11-14

- Shipped `pihti-dedup` 0.35.0: expand and select STEP assembly branches,
  mix selections across levels, and save and recall named drawing groups
  independently of simulation metadata.

- Shipped `pihti-dedup` 0.34.5: retry dense STEP display meshes at coarser
  tolerances before rejecting them. Hayashi's optics setup fits the existing
  viewer limit without dropping parts or changing the export geometry.

## 2026-10-27

- Moved the OLED sleeve upper grip rearward onto the short mount wall and
  enlarged only the display window top by 1.5 mm. Preserved grip spans and
  finishing, verified hardware clearance with BRep, and refreshed face-down STL/ZIP.

- Corrected the downloaded OLED to the proven mount's 21 x 23 mm hole pattern
  and centred its PCB on the unchanged mount. Aligned four screws and the cover
  window/pockets, retaining snug-fit features; refreshed the face-down print ZIP.

- Centred the owner's snug OLED sleeve grips and enlarged all four side knobs
  another 0.5 mm inward per side. Added matching 1 mm internal top/bottom stops
  to take up vertical play. Both grip openings are 28.6 mm. Refreshed the validated
  face-down sleeve STL and complete print ZIP, retaining other bundle meshes.

## 2026-10-26

- Replaced the OLED sleeve outer-front fillet with a 0.6 mm chamfer and
  included its validated high-resolution STL in the print ZIP, display face
  down at Z=0. Preserved all six owner finishing features and ten existing STLs.

- Used the owner photo and correct screw pattern to estimate a symmetric
  32 mm printed OLED holder. Mirrored the sleeve grips and added an editable
  printed-holder width with 0.3 mm side clearance; physical fit remains a trial.

- Centred the OLED holder sleeve on the proven screw-hole pattern, correcting
  unequal side borders while preserving all five owner-added finishing features,
  hole locations and the viewing aperture. Finished print exports remain unchanged.

- Added a full OLED holder sleeve trial with holder-aligned sidewalls, a
  panel-parallel rear edge and the original tilted display face. Friction
  pads engage the printed holder; the low viewing lip and existing fits remain.
  Native travel checks clear; physical fit testing is pending.

- Added an optional low-lip OLED cover trial: concealed hardware, PCB-edge
  friction pads and a 0.7 mm bevelled viewing lip. Existing parts and the
  finished print bundle remain unchanged; physical fit testing is pending.

- Kept grips inside the multibody case STL for the owner's fuzzy-skin workflow,
  removed the separate grip print and refreshed the complete print ZIP.

- Corrected both panel STL orientations to lie outside-face down at Z = 0,
  ears up. Updated the validated print ZIP without changing CAD or mesh detail.

- Exported the owner-finished sensor box as eleven validated high-resolution
  millimetre STLs and a complete ZIP with quantities and source hashes. Finished
  true named 4 mm ear controls on both panels; final frame and withdrawal
  checks clear apart from the intentional snug OLED seat.

- Reused the complete proven rear panel face and all four finished openings
  in the removable-panel variant. Native solid comparison matches the ready
  part, while retaining the new ears and documenting their existing root
  clearance contacts separately.

- Switched removable-panel fastening to M3 screws directly into printed
  spacers, removed the eight inserts and added adjustable 2.5 mm starting
  pilots. Preserved the owner's finished edges and proven OLED fit.

- Simplified sensor-box spacers to plain blocks and straight bores, shortened
  the front returns using the wire-gap space, restored the shared OLED and
  added aligned rear USB/SD access. Native panel and SD withdrawal checks pass;
  spacer edge finishing is left to the owner.

- Added a native removable-panel prototype for humidity and ADC/divider boxes
  in `ElectronicsBox/modular-sensor-box`: independent front/rear blanks, mount
  spacers and a fit fixture sharing the current enclosure, frame and selected
  electronics. Preserved the front wire gap; button and instrument cutouts
  remain deferred. Native sleeve and panel withdrawal checks passed.

## 2026-10-08

- Shipped `pihti-dedup` 0.34.4: clearly label rename previews before any files
  change. When the checked assemblies use another copy, show a neutral ready
  state and Confirm rename instead of suggesting a failure or manual repointing.
  Keep Inventor's reference check and ledger accounting on confirmation.

- Shipped `pihti-dedup` 0.34.3: compact folder cards with one name, inline
  Copy path and a single file count; additional subfolder files appear only
  when present. Remove duplicate path text and count rows. Group sourcing
  navigation separately from Save changes and its status; put New option beside
  the options list. Remove redundant sourcing-overview breadcrumbs and group
  Find with status filters in the left rail.

- Shipped `pihti-dedup` 0.34.2: restore the folder description as the cardâ€™s
  primary content; place sourcing and brainstorm navigation in a separate
  compact card, with the option count inline.

- Shipped `pihti-dedup` 0.34.1: prominent folder sourcing actions and
  brief plain-text folder overviews, replacing the clipped Markdown
  rail preview. The existing full note reader/editor remains one button away.

- Shipped `pihti-dedup` 0.34.0: Markdown brainstorm boards inside design
  folders, with batch URL paste, named-link capture, image paste/drop,
  live preview and Ctrl+S. Boards stay separate from detailed sourcing options.

- Shipped `pihti-dedup` 0.33.0: folder-focused sourcing workspaces with a
  persistent option rail, local Find, Add and Save; compact archive overview;
  clearer fields, folded CAD links, Read/Write/Split notes, and an enlarged
  reference-image viewer. Saves stay in the workspace and navigation protects
  unsaved edits.

- Shipped `pihti-dedup` 0.32.0: native submission reports for issue/PR
  dependency checklists; Windows student setup, local viewer and report launchers;
  contributor onboarding and GitHub missing-file/PR templates.

- Shipped `pihti-dedup` 0.31.4: exclude ignored staging documents from
  Doctor/where-used referrers while retaining them in filename-resolution checks.
- Investigated student merge dependencies, recorded native exceptions for eight
  indirect/stale names and established assembly/drawing submission acceptance checks.

- Preserve saved vessel/probe simulation preparation, shared CAD components,
  Doctor disposition and completed session evidence. Correct the bellows-probe
  folder spelling by owner request; settled the remaining unused-copy renames
  through native Inventor checks and retired the owner-confirmed superseded
  original assembly. The working tree is clean.
  See log/2026-10-08-tidy-working-tree.md for gates and remaining paths.

## 2026-10-07

- Shipped `pihti-dedup` 0.31.3: show deferred Doctor assemblies with a
  preview thumbnail, linked filename and separate folder line.

- Shipped `pihti-dedup` 0.31.2: prepare cold coloured STEP geometry in a
  bounded low-priority worker process while Catalog stays responsive. Oversized
  assemblies keep the still image without a second geometry-only tessellation.

- Shipped `pihti-dedup` 0.31.1: persist coloured inspector geometry and
  oversized-model refusals across navigation and restarts; keep saved overrides
  live while allowing browser reuse of unchanged mesh payloads.

- Shipped `pihti-dedup` 0.31.0: keep STEP exports in place, show progress,
  and add reversible Doctor-later dispositions that expire on assembly changes.

## 2026-10-01

- Shipped `pihti-dedup` 0.30.5: add the target simulation role with an amber
  colour preset to the STEP viewer, saved metadata and simulation bundles.

- Shipped `pihti-dedup` 0.30.4: the large STEP viewer shares the inspector's
  Y/Z orientation, X/Y/Z section cuts and section-position slider. Orientation
  is remembered per file; sections affect only the displayed view.

- Shipped `pihti-dedup` 0.30.3: inherit solid-body STEP colours on their
  faces, preserving explicit face overrides. This restores the RT-65D colours.

- Shipped `pihti-dedup` 0.30.2: preserve STEP face colours in the inspector
  and STEP viewer, while retaining occurrence picking and saved colour overrides.
  Coloured meshes now use the inspector's fine viewport tessellation.

- Shipped `pihti-dedup` 0.30.1: browse STEP sources by folder and search names
  or paths, with a direct STEP-edit action in the catalog inspector. Catalog,
  enlarged and part-page 3D previews show STEP occurrence colours and saved
  simulation colours through the same reader as the STEP editor.

- Shipped `pihti-dedup` 0.30.0: dedicated STEP viewer with part picking,
  stable named-occurrence maps, simulation names/materials/electrical roles,
  role colour presets and individual colours. Prepared AP242 STEP and JSON
  bundles preserve world geometry in millimetres, report unmatched parts and
  flatten assembly occurrences into distinct named products. Original Inventor
  files and the STEP mirror stay read-only. Simulation export requires complete
  material and role assignments; the repeat-export module reapplies the map.

## 2026-09-29

- Shipped `pihti-dedup` 0.29.1: a reference repaired manually in Inventor no
  longer stays blocked because its old filename survives as an inert byte
  string in the IAM. A missing-reference row now offers **Recheck Inventor**;
  the guarded action opens the assembly with unresolved dialogs suppressed,
  verifies that Inventor has no direct descriptor with that name, and records
  only that assembly/name pair. The STEP queue and CLI then ignore the fossil
  without hiding the same missing name in any other assembly.
- Shipped `pihti-dedup` 0.29.0: the STEP mirror is an action queue instead of
  three overlapping inventories. Safe missing and stale files appear once
  under **Ready to export**, name their exact state and timestamps, and get a
  direct Export or Re-export button while Inventor is running. Assemblies that
  would prompt now appear once under **Blocked by references**, identify the
  referenced child and every matching workspace path, and link to the exact
  Doctor decision. The file page preserves this context and provides a route
  back. Doctor exposes full paths, labels each rename input, and keeps the
  compare-and-keep choice visible instead of hiding it in a disclosure.
  Rename repair now carries geometry-equivalent STEP copies to the renamed
  source and the assemblies Inventor saved and verified, so one rename does
  not make those same files reappear as stale or newly blocked work. Deleted
  files in Doctor's Git evidence render their last preview from the parent of
  the deleting commit instead of showing a broken image.

## 2026-09-25

- Shipped `pihti-dedup` 0.28.0: sourcing shows where you already are. The
  owner kept getting lost going to Sourcing and back, with two options for
  one small assembly and more to come. A catalog folder now lists its own
  options under its files in a Sourcing section: file-sized tiles with the
  note's first picture, title, status, price, and `for` files, furthest
  along first (received, ordered, quoted, candidate) and rejected ones folded
  into one "N rejected" row that opens in place. Hovering or arrowing onto a
  tile shows its facts in the inspector (vendor, part number, price, status,
  the link, the files) with an Edit option chip; a click opens the editor.
  The folder card's Sourcing line is the count plus Add option. A file's
  page lists its options in the File card, newest first, gathered from any
  folder whose note names the file, with Add option pre-set to that file;
  Save and Cancel return to the page the editor was opened from.
  `/sourcing/<folder>` now redirects to the folder's section, so old links
  keep working; the archive-wide Sourcing tab stays.
- Shipped `pihti-dedup` 0.27.2: the viewer's persisted inventory leaves
  Dropbox. With the viewer on two machines, both wrote
  `.pihti-dedup/inventory-default-v1.json` beside the synced workspace and
  Dropbox kept a conflicted copy. Every inventory scope now lives in the
  machine-local cache root, `%LOCALAPPDATA%\pihti-dedup\<workspace-id>\inventory\`
  (or under `PIHTI_DEDUP_CACHE_ROOT`), beside previews and meshes. The first
  start after upgrading reads a still-present `.pihti-dedup/` copy once as a
  warm start, validated against the disk like any snapshot, then writes only
  the new place; the old file is never touched, so delete it by hand. Doctor's
  Git-history previews moved to `git-previews\` in the same root, closing
  that open direction. Nothing writes `.pihti-dedup/` any more: new quarantine
  runs already go to the sibling `PIHTI-quarantine/runs/`, and older runs
  there stay restorable. `serve` now prints `machine-local cache:` for the
  root.
- Shipped `pihti-dedup` 0.27.1: the STEP mirror no longer opens an assembly
  that names a part nobody has. `BoronProbe_2026/parts/C25K22A4CU.iam`
  names vendor parts that lived on a student's OneDrive, so Inventor raised
  Resolve Link and the batch hung on the dialog; the 0.24.4 rule caught only
  names carried twice and old names of open ledger renames, because treating
  every missing name as a skip stopped all 239 assemblies. Now any part,
  assembly, or presentation name an assembly embeds that no workspace file
  outside `OldVersions` carries is "needs Doctor" ("<name> is missing"),
  unless Inventor finds it outside the workspace (its template names such as
  `Standard (mm).iam`, from a built-in list and the installed Templates
  folders; files under the Content Center Files folder the project file or
  Inventor's default names; project library folders), it is the tail of a
  longer name the same assembly embeds (the byte scan cutting a name at a
  storage sector), or it is the old name of a settled rename. On this tree
  32 of 239 assemblies are skips: the 27 from before and five whose parts
  are gone (`C25K22A4CU.iam`, `C70TCK2MBGA.iam`,
  `BoronProbe_2026_exploded.iam`, `BoronProbe_2026_non-bellows.iam`,
  `OLED 2.42 12864.iam`). Doctor's **Missing file** section and Assemblies
  counts use the same classification, so the two pages agree.
- Shipped `pihti-dedup` 0.27.0: one layout on every page, and Doctor rows
  that fix through Inventor. Renames, Duplicates, Doctor and its three
  sub-pages, Removed, the STEP mirror (now a top-bar tab), Sourcing, the part
  page and the folder page all use the catalog's shell: what you look at, its
  facts and actions in the wide left rail, the page in the middle, navigation,
  filters and jump lists in the narrow right rail, both pinned; the catalog
  itself is unchanged. The main column's top line stays in the flow, so the
  Renames filter no longer slides over the first card, and cards sit
  left-aligned at a reading width. Explanatory paragraphs are cut to a few
  words; coloured edge bars are gone. Doctor's queue is one line per item.
  Its Assemblies section lists only assemblies with a real problem (37 on
  this tree instead of 258). On a missing file's page each assembly that names it gets a file choice and
  **Fix in Inventor**: Inventor opens that one assembly with its
  skip-unresolved-files option (no Resolve Link dialog), repoints, saves, and
  verifies it, and the rename ledger marks it repaired (settled once every
  assembly is done); a missing file with one obvious answer is fixed from the
  queue itself, and the assembly page carries the same row. A name carried
  twice gets one row per copy with a suggested unique name and **Rename and
  fix in Inventor**. Without Inventor the rows say "Start Inventor". The part
  page's Rename moved into the left rail as a compact card, and the yellow
  "Part Number differs from the filename" callout is gone: a Part Number that
  does not follow a rename is normal in Inventor.
- Shipped `pihti-dedup` 0.26.0: **Export fresh STEPs** on the STEP mirror
  page. With Inventor open, one button runs the `step-mirror sync` batch from
  the viewer: every missing and out-of-date copy, oldest first, leftovers
  closed first, files open in Inventor and needs-Doctor assemblies passed
  over, past a timeout while Inventor still answers, one `export.log` line per
  file. It runs on its own thread; the background export waits meanwhile, a
  second press does nothing, and **Stop after this file** ends it early. A
  status line (exporting n of m and the file, stopped with the reason, or
  finished with the counts) and the Mirror counts update every 3 s while it
  runs. Without Inventor the button is replaced by "Start Inventor, open
  PIHTI.ipj, then come back"; the viewer never starts Inventor.
- Shipped `pihti-dedup` 0.25.0: one quiet mesh-tools line under every 3D
  preview (inspector, part page, Enlarge). Still | 3D, remembered for every
  file: Still shows the source image (Inventor's own thumbnail for `.ipt` and
  `.iam`) and downloads nothing, and Enlarge then shows that still large. Y up
  | Z up: Inventor files now open Y up at Inventor's Home view (front, right,
  top), STL, 3MF and STEP keep the stills' Z-up view, and a flip is remembered
  per file. Section Off / X / Y / Z with a slider across the part: the half
  toward you is cut away and the inside shows darker; it resets when another
  file is shown, and Enlarge opens with the same up axis and section. The
  inspector's preview keeps its height with the line in place. A lost WebGL
  context no longer leaves every later file on its still: the next file (or 3D
  again) gets a new viewer.
  A STEP too heavy at the viewport tolerance (the three-bellows assembly is
  3.8 million triangles) now retries at the coarse tessellation before the
  inspector refuses it as too large.
- Shipped `pihti-dedup` 0.24.4: the STEP mirror no longer opens an assembly
  that would make Inventor stop and ask. Before an `.iam` is exported, the
  names it embeds are looked up in the workspace: a name carried by two or
  more files (Non-Unique Project File Names) or a name an open rename left
  behind (Resolve Link) makes the assembly `needs-doctor` instead; it is
  listed at the end of `sync`, under Needs Doctor on the STEP mirror page with
  a link to that name's Doctor page, and counted on the `sync` and `status`
  lines. `step-mirror export --force` opens one anyway. Documents a timed-out
  export left open without a window are recorded and closed at the next
  `sync`, `export`, or background tick, never one with a window or one
  another open document uses. `sync` prints one line per folder
  (`--verbose` for one per file) and names failures by short name; every
  attempt, with its full path, goes to `export.log` at the mirror root
  (rotated at 5 MB, one old log kept), which the page's Last exports reads.
- Shipped `pihti-dedup` 0.24.3: a shown 3D view can be enlarged. A quiet
  Enlarge button at the inspector's foot (and under the part page's view), or
  F on the shown tile, opens a window-sized dialog with the same mesh, no
  second download, on its own camera: drag turns, the wheel zooms to the
  pointer, right- or Shift-drag pans, double-click refits, and a window resize
  refits. Escape, Ã—, or a click outside closes it and returns focus to where
  it was opened; the small view keeps its own camera.
- Shipped `pihti-dedup` 0.24.2: `step-mirror sync` no longer stops the whole
  batch on the first file Inventor is slow to answer for. After a timeout it
  probes the session once; if Inventor answers, the batch continues past that
  one file (left as `timeout`) instead of abandoning everything still queued.
  Only a session that genuinely stops answering (a modal dialog left open)
  still stops the batch, and the CLI now says so on its own line
  (`stopped: Inventor is not answering (a dialog may be open) Â· N not
  started`, exit 1); a batch that runs to the end with some failures lists
  them by path and outcome after the counts.
  The viewport also tessellates STEP finely now (a bolt thread that looked
  like a low-polygon export was the viewer's own coarse setting; the stills
  stay coarse), and cached meshes rebuild on next view.

- Shipped `pihti-dedup` 0.24.1: the STEP mirror index is swapped into place
  with a short retry, because Dropbox holds a freshly written file for a
  moment and the first real `step-mirror sync` lost one index write to that
  lock (the exports themselves were unaffected).

- Shipped `pihti-dedup` 0.24.0: the STEP mirror. Every Inventor part and
  assembly in the default scan scope gets a STEP copy, exported by Inventor
  itself into the sibling folder `PIHTI-step` beside the workspace (override:
  `PIHTI_DEDUP_STEP_MIRROR`), outside the workspace and outside git, carried by
  Dropbox, regenerable. Each copy is the source's name plus `.step`
  (`lp-box.iam.step`), because seven folders hold a part and an assembly with
  one stem. `mirror-index.json` records the source state each copy came from.
  While the viewer runs with Inventor open, a background job exports one stale
  or missing file per refresh, oldest first, skipping files open in Inventor
  and backing off a minute after a failure; nothing runs without Inventor. The
  3D view now turns `.ipt` and `.iam` files from their current STEP copy; the
  inspector offers "export now" when there is none, the part page's File card
  names the copy's time, and a quiet "STEP mirror N / M" in the top bar opens
  a page listing missing and stale copies and the last exports. The CLI has
  `step-mirror status`, `sync [--budget-seconds N] [--launch]`, and `export`.
- Shipped `pihti-dedup` 0.23.2: the inspector's still-to-3D swap no longer
  visibly jumps. The WebGL viewport reads its clear colour from the preview
  box's own CSS background instead of Inventor's light-blue (which never
  applied to an STL/3MF/STEP still in the first place), fits its home camera
  to the mesh's actual projected outline rather than its bounding box's
  corners so the swap does not change scale, and reveals the canvas only
  once its first frame has actually rendered. Heavy meshes load faster and
  further: the binary drops its per-triangle normals by default (a browser
  derives a flat normal on the GPU from screen-space derivatives instead;
  `?normals=1` still serves the older payload for one that cannot), which
  lifts the cap from 400,000 to 2,000,000 triangles, and above about 5 MB in
  flight the inspector names the download ("Loading 3D Â· N MB") beside the
  still image while it waits.

## 2026-09-24

- Shipped `pihti-dedup` 0.23.1: the inspector's preview gets real room. The
  Legend is one compact row of its nine badges, wrapping to two rows, each
  badge's meaning in its tooltip; the folder note's budget in the left rail is
  now `clamp(4rem, calc(100vh - 46rem), 8rem)`; the inspector keeps a preview
  area at least 240 px tall on any window 800 px tall or more, which the 3D
  view fills, with the file's facts scrolling below it. At 1920 wide the 3D
  view is 383Ã—240 at 900 px tall (none before), 383Ã—331 at 1000 px (383Ã—127
  before), and 383Ã—143 at 700 px. Previews and meshes move out of the
  workspace and out of Dropbox to a machine-local cache root,
  `%LOCALAPPDATA%\pihti-dedup\<workspace-id>\` (`~/.cache/pihti-dedup/...`
  elsewhere, `PIHTI_DEDUP_CACHE_ROOT` to override); a root that resolves into
  a packaged app's private AppData tree is refused. `warm-previews` and the
  viewer print the root they use. The old `.pihti-dedup/previews/` is no
  longer read and can be deleted.
- Shipped `pihti-dedup` 0.23.0: an STL, 3MF, or STEP file turns in 3D. In the
  catalog inspector and on the part page its still preview gives way to a
  WebGL view on Inventor's light-blue backdrop, in the same isometric home
  view: drag to turn, wheel to zoom toward the pointer, right-drag or
  Shift-drag to pan, double-click to return home. The mesh is fetched only for
  the file the inspector shows, after it has rested there for 150 ms, from a
  new `/mesh/<path>` route that reuses the preview loader, caches a compact
  binary under `.pihti-dedup/meshes/`, and refuses meshes above 400,000
  triangles; the still image stays whenever there is no mesh and says why in
  one line. `warm-previews --meshes` builds every mesh once. Folder pages now
  show every file they hold; only archive-wide search keeps **Show 48 more**,
  which now lands on the first tile it reveals.
- Shipped `pihti-dedup` 0.22.0: Duplicates lists byte-identical files only.
  A same-name group with mixed bytes shows each identical set as its own
  group with the guarded Delete; a member whose bytes match nothing is not
  listed, and same-name/different-bytes groups move to Doctor, counted in the
  rail as "N name clashes â†’ Doctor". Doctor's name session leads each member
  with the rename and its Inventor repair; consolidating different-byte
  revisions stays behind a closed "Consolidate after comparing in Inventor"
  section, and "Keep only this" / "Quarantine this" are gone. `.newVer` files
  are named for what they are, Inventor save leftovers: an identical one is
  offered only **Remove leftover**, and one that differs from its original,
  or has none, is listed under Doctor's **Interrupted saves** to compare in
  Inventor, never removed. After a repair, a top-level assembly that names
  the renamed part only indirectly is recorded as `indirect` and stops
  showing a missing name until Inventor saves it again; the workbench shows
  renamed destinations without a click. The Renames page reads at a glance: a
  one-line head per entry with its state, referrers with badges, copy-ready
  paths beside them, a settled filter in the rail, and the green repaired
  state for any repaired entry. The Git-history answer and the folder-card
  flag are reworded in plain words: "No commit of this repository ever had a
  file with this name", and "cover" (the sidecar key stays `featured`, with
  `cover: true` read the same).

- Shipped `pihti-dedup` 0.21.1: two fixes from the first real repair run. A
  referrer whose matching descriptors all resolved to another file keeping
  the old name (`no-descriptor`) was counted as unrepaired; it is not
  applicable to the rename and no longer blocks `settled`, `will_prompt`, the
  CLI exit code, or the web toast â€” it is reported as "uses another file with
  this name" instead of "not repaired". Every workspace-taking subcommand
  (`scan`, `serve`, `merge-cleanup`, `warm-previews`, `meta seed`,
  `standard-parts`, `notes check`, `rename`) now refuses a folder without an
  `.ipj` file at its root before walking anything, so pointing the tool at
  the wrong directory fails fast instead of scanning it.

- Shipped `pihti-dedup` 0.21.0: a rename can repair its referring assemblies
  through the running Inventor session, without Design Assistant. Inventor
  opens each referrer invisibly before the file moves, repoints the matching
  references to the new file, saves with `Save2(False)`, and reopens to
  verify; a document already open in Inventor is skipped and named. A
  fully repaired rename is recorded settled, and the where-used index drops the
  old name the saved assemblies still carry as a fossil string. Every Inventor
  call runs on a worker with a progress timeout, so an open dialog produces a
  "did not answer" message instead of a hung page. Doctor name sessions and the
  part page offer the repair when Inventor is running; the CLI twin is
  `pihti-dedup rename <path> <new name> --repair [--dry]`. Needs the new
  `inventor` extra.

- Shipped `pihti-dedup` 0.20.2: the stylesheet and script URLs carry the
  file's modification time, so a viewer update is a new URL in every browser
  (a Firefox-based browser kept the old stylesheet through a hard refresh);
  a current version is cached as immutable, anything else stays `no-store`.

- Shipped `pihti-dedup` 0.20.1: every file tile is one grid column wide. A
  file with a description or sidecar prose no longer becomes a two-column
  image-and-story card, which stretched its whole grid row to its own height;
  the text takes at most two clamped lines under the name, with the whole text
  in its tooltip (a Description also fills the inspector's Description row).
  The tallest row on `ContentCenter/Aluminium-profiles` measures 251px at
  1920 wide.
- Shipped `pihti-dedup` 0.20.0: sourcing notes. A folder's bought parts and
  the options for them live in `<folder>/sourcing/`, one Markdown note per
  option (title, vendor, part number, link, price, status, the folder's CAD
  files it is for, date, then free prose), with pictures and PDFs in
  `sourcing/attachments/`. **Sourcing** in the top bar lists every option in
  the archive grouped by status (`candidate`, `quoted`, `ordered`,
  `received`, `rejected`); each folder has its own page of option cards with
  pictures inline, a Status card to narrow them, and **Add option**. The
  editor has the fields as inputs, the folder's CAD files as checkboxes, a
  live preview, and paste or drop of a picture or PDF into the text to
  attach it. The folder card in the catalog carries one Sourcing line at a
  fixed height, a file named by an option gets a `sourced` badge (now in the
  Legend, which grows by one row), and the inspector states the option
  titles. `notes check` also reports a sourcing note that does not parse or
  whose status is not one of the five. Notes are never committed and
  deleting an option is not built.

- Shipped `pihti-dedup` 0.19.2: word badges instead of corner dots. Every
  tile mark is now a short lowercase word in a small tinted box, in the hue
  it already had: `clash` (same name, different bytes), `copy` (identical
  copy elsewhere), `renamed` (same bytes, other name), `unhashed` (same
  name, bytes not compared), `generic` (generic name), `newer` (a newer file
  with this name exists), `main` (main assembly), and `featured`. They sit in
  a row under the tile's size line, never over the preview; each badge's
  tooltip carries the long meaning. When one tile's badges wrap, the whole
  grid row gets the taller badge row, so size lines stay level. The inspector,
  the part page's File card and toggles, and the Legend use the same badges;
  the Legend keeps each meaning beside its badge and stays at one height and
  one place on every catalog and part page.

- Shipped `pihti-dedup` 0.19.1: one fixed legend and the placement toggles in
  the inspector. The left rail's last card is now **Legend** on every catalog
  and part page, always listing every mark in the same order, so it no longer
  changes size or moves between pages. The folder card keeps one height, so
  the inspector's top and the legend's top stay at the same place on every
  page at a given window height. The inspector carries **Make main assembly**
  and **Feature on folder card** at its foot for the file it shows; setting
  acts at once, clearing asks with the file's name, and the page returns to
  the same folder with the tile focused. The part page lists the file's own
  marks in its File card and keeps its toggles.

- Shipped `pihti-dedup` 0.19.0: featured files and smaller main assemblies.
  A second sidecar flag, `featured: true`, puts a file at the front of the
  preview strip of every folder card above it, without a place among the main
  assemblies. Heroes and featured files are set and cleared only on the part
  page, with **Main assembly** and **Feature on folder card** side by side;
  clearing either asks first. The inspector no longer has a hero button and
  states "Main assembly" and "Featured" as facts. **Main assemblies** tiles are
  file-tile size, and on the root page each names its folder as a link with an
  **Open folder** action beside it. Every tile mark is now a dot in the
  tile's top-right corner in one order (copies, generic name, newer file,
  hero, featured), matching the legend; the coloured tile edges and the gold
  left bar are gone. After the manual picks, a folder card's strip goes
  round-robin across its subfolders, taking each one's best representative:
  a top-level assembly, then any assembly, then a part, then an export with a
  cached render, largest first.

- Shipped `pihti-dedup` 0.18.1: one icon for the browser tab, the top bar, and
  the MkDocs site: a bold P drawn as a path on a navy tile, legible at 16px.
  The old icon set five letters in two fonts and two low-contrast colours.

- Shipped `pihti-dedup` 0.18.0: `pihti-dedup notes check .` is the gate for
  a visual pass (`.agents/visual-pass.md`): it reports an authored folder note
  that still carries the generator marker, an authored note whose first line
  under the title is not a summary sentence, and a metadata sidecar whose
  frontmatter does not parse. Read-only; exit code 1 when anything is found.

- Shipped `pihti-dedup` 0.17.0: main assemblies. Any file can be marked a
  hero with one click, either with **Set hero** in the catalog inspector or on
  its part page. The mark is `hero: true` in the file's metadata sidecar. A
  missing sidecar is created from iProperties, and an existing one changes by
  that one line. A folder's heroes lead its page as a **Main assemblies** row
  of double-width tiles, and they are not repeated among its files. The catalog
  root lists every hero in the archive with its folder. Folder-card strips
  start with the heroes below them. A gold bar on the tile's left edge marks a
  hero, and the legend explains it. The folder note in the left rail now shows
  its authored part as rendered Markdown in a fixed space, so the inspector
  below it stays in the same place on every folder. A longer note fades out and
  opens in a reader, with **Edit** for the editor. The top bar no longer shows
  a count of recoverable files; the Removed page's History rail holds that
  count.
- Shipped `pihti-dedup` 0.16.0: a helper moves standard fasteners into
  `ContentCenter/Fastners`. Doctor has a fourth card, **Standard parts**, with
  the candidate count. Its page lists every `.ipt` outside the library that has
  a `standard` iProperty, a JIS, ISO, DIN, or ANSI designation in its name, the
  library's naming convention, or a fastener description. Each row shows that
  evidence, the destination, and the number of referring documents. A uniquely
  named part moves with one confirmed **Move**, because Inventor finds it again
  by filename. The move is recorded in the rename ledger, and `/renames` shows
  it as a move. A byte-identical copy already in the library can be sent to the
  recoverable quarantine with its survivor named. A name that exists elsewhere
  is refused and links to Collision Doctor. **Skip** hides a row for the current
  browser tab. `pihti-dedup standard-parts . --dry` prints the same table, and
  `--apply --references-checked` runs only the plain moves.
- Shipped `pihti-dedup` 0.15.0: the catalog is thumbnail-first. Catalog and
  part pages share one three-column layout: a wide left rail with folder or
  file facts, the folder note behind a **Note** button, a hover and keyboard
  inspector, and a legend for the tile marks; the thumbnails in the middle;
  and the folder tree on the right. Both rails stay pinned at every scroll
  depth, and a long tree scrolls inside its own card. One line above the
  thumbnails holds the breadcrumb and an instant filter, and Enter still runs
  the global search. Folder cards carry a strip of six previews from their
  subtree and sit in their own grid, with the folder's files in a separate
  grid below. File tiles are marked for same-name collisions, identical
  copies, same-bytes copies under another name, generic names, and newer
  same-named files, all derived from the existing inventory. At the root,
  the `PIHTI.ipj` project file stands in the rail instead of a tile. Preview
  URLs carry a version key from the file's stat, so the browser keeps an
  unchanged preview for a year and fetches a changed one at once. Catalog
  pages may be reused for five seconds, and hovering a folder link
  prefetches its page. The part page packs the preview, iProperties, and mass
  into one sheet, with Where used and the sidecar side by side and rename
  behind a disclosure.
- Shipped `pihti-dedup` 0.14.0: the viewer now serves every page from an
  in-memory snapshot of the workspace instead of walking the filesystem on
  each request. A background refresher revalidates the snapshot every few
  seconds while someone is browsing (about once a minute when idle), hashing
  only new or changed files, and swaps the new snapshot in atomically. The
  persisted inventory under gitignored `.pihti-dedup/` is adopted immediately
  on startup, so a restart is not a cold start. The where-used index, the
  filename-location map Doctor uses, and the merged-PR history from Git are
  refreshed the same way, so Doctor and Duplicates no longer pay their own
  walk or a git subprocess per page. Every mutation still revalidates the
  live disk synchronously before acting and invalidates the snapshots
  afterwards; Duplicates' **Refresh** remains the explicit forced full
  verification. `pihti-dedup serve --refresh-seconds N` sets the period; `0`
  restores the previous validate-on-every-request behaviour, which is also
  the default for `create_app()` in tests. The directory walk itself was
  rewritten on `os.scandir` with string paths (130 ms â†’ 38 ms on the
  1,182-file workspace), and the where-used walk got the same treatment.

## 2026-08-06

- Shipped `pihti-dedup` 0.13.0: Doctor now starts from an assembly workbench
  instead of forcing imported geometry through a global filename queue. Each
  `.iam` workbench shows its direct embedded missing, ambiguous, and generic
  names; previews every current candidate; keeps the assembly path and safe
  Inventor sequence visible; and returns guarded renames to the same assembly
  context. Missing references query every reachable Git ref by exact filename.
  The inline history distinguishes never-tracked import/vendor dependencies
  from repository files, previews historical Inventor geometry, and identifies
  rename destinations that still exist with a copy-ready current path.

- Shipped `pihti-dedup` 0.12.0: the new **Doctor** view turns filename repair
  into a persistent session. Collision groups and generic imported names such
  as `Body001.ipt` open by filename, keep every remaining original visible
  through sequential guarded renames, retain the renamed destinations, and put
  the shared referring assemblies beside copy-ready file and folder paths. The
  rename ledger now reports what Inventor will do from the live workspace rather
  than freezing its headline at rename time, while preserving a note when that
  outcome changed. The static **Local quarantine** label is replaced by a live
  recoverable-file count linking to Removed.

- Shipped `pihti-dedup` 0.11.0: manually reviewed different-byte collisions can
  now remove one selected revision or be consolidated around one explicitly
  chosen survivor. **Quarantine this** removes only its row; **Keep only this**
  revalidates the survivor and every candidate, then moves the non-survivors
  and their metadata sidecars to the sibling `PIHTI-quarantine/runs` store, and
  records old path â†’ survivor, hashes, possible filename-based referrers, and
  recovery manifest in a durable consolidation ledger. The searchable
  **Removed** view answers later missing-path questions, old part URLs explain
  where the file went, and a guarded Restore action returns the complete event
  to its original paths. Rows in merged-PR top-level folders now carry an orange
  PR badge and edge marker so submission material is identifiable at a glance.
  Pre-existing files merely edited by a PR receive a neutral history badge,
  distinct from the orange deletion-candidate treatment.
  Cleanup actions optimistically remove the affected row/card, stale inventory
  requests cannot repaint older HTML over the result, and a repeated action
  from another stale tab resolves to the existing recovery event instead of an
  alarming missing-group error. Removed-path and survivor contrast is balanced.
  Removed events are compacted into ten-minute cleanup sessions with collapsible
  bodies and a status/action rail. The merged-PR reset is labelled **No PR
  filter**, matching its actual behavior rather than implying a union filter.

- Shipped `pihti-dedup` 0.10.2: duplicate rows distinguish the two Windows Open
  dialog targets. **Copy folder** supplies the directory accepted by the address
  bar; **Copy file path** supplies the complete path for the bottom **File name**
  field. Inventor's address bar can navigate to the containing directory but
  rejects a file path even when that file is visibly present there.

- Shipped `pihti-dedup` 0.10.1: duplicate-row Copy now places the complete
  absolute Windows path on the clipboard. Inventor's Open dialog interprets a
  relative path from its current folder, not from the active project workspace.

- Shipped `pihti-dedup` 0.10.0: folder notes now open in a larger, browser-resizable
  workspace. Preview and editor scroll independently, so Save and Close remain
  available for a long note, and the preview safely re-renders Markdown as the
  owner types without saving. Restored the Inventor project's workspace display
  name to `Workspace`; its actual workspace remains the repository root (`.`).

- Shipped `pihti-dedup` 0.9.0: metadata now tells the story directly in the
  Catalog. Sidecar prose and useful Inventor Description values produce wide
  image-and-story file cards; status, tags, material, and nonredundant Part
  Numbers appear as compact chips. Metadata-poor files remain small, and
  iProperties are cached until the source file's size or modification time
  changes. Authored folder summaries use taller, multiline cards, the current
  folder summary is promoted into its heading, and the Catalog root shows the
  repository README's opening purpose statement.

- Shipped `pihti-dedup` 0.8.0: folder notes on Catalog routes are now a
  one-click modal instead of a disclosure â†’ folder page â†’ raw-editor chain.
  Rendered Markdown and the token-protected editor sit side by side, generated
  inventories are readable in place, and Ã—, **Close**, backdrop click, and
  Escape all dismiss the modal. Save returns to the same Catalog folder and
  automatically reopens the modal with success or validation feedback; the
  dedicated folder page remains an optional full-page link with breadcrumb and
  rail-card exits to the current folder, parent folder, and Catalog home. The
  editor asks for a one-sentence summary below the title, which existing folder
  cards render as their short description. The web app now uses the exact SVG
  favicon configured for local MkDocs.

- Shipped `pihti-dedup` 0.7.2: fixed folder-note Markdown at its source. The
  README generator now refreshes every file that still carries its ownership
  marker, including old generated files that no longer meet today's creation
  heuristic, while marker-free authored notes remain immutable. Its template is
  now a clean generated inventoryâ€”title, explanation, main assembly, assemblies,
  and partsâ€”without empty Purpose/Notes/Status headings. A guarded
  `--refresh-only` mode migrated all 36 generated folder READMEs and `INDEX.md`
  without creating new documents. Staging, caches, save history, `Design Data/`,
  and `Templates/` are explicitly excluded.

- Shipped `pihti-dedup` 0.7.1: rendered folder notes now use readable prose
  sizing, heading hierarchy, line length, spacing, and a contained note surface.
  The raw editor explains the small amount of Markdown structure it needs and
  supplies a valid empty-note example. The hand-authored `bellows/README.md`
  was normalized from six unstructured linesâ€”which Markdown correctly collapsed
  into one paragraphâ€”into a heading, purpose paragraph, and labelled fact list.

- Shipped `pihti-dedup` 0.7.0: the Catalog is now a folder-first browser instead
  of one 1,218-tile document sorted by full path. `/catalog` shows the immediate
  top-level systems and root files; `/catalog/<folder>` adds durable drill-down
  URLs, breadcrumbs, immediate child-folder cards with subtree counts, the
  current branch in the stationary rail, and only files directly at that level.
  Large folders and global server-side searches reveal 48 thumbnails at a time
  behind an explicit **Show 48 more** control. Folder notes are folded into the
  current folder and raw editing stays on the dedicated note page. On the live
  workspace the landing response fell from about 956 KB to 57 KB, from 1,218
  file tiles to one root file and 18 system cards; `3D-printing` now sends 48 of
  its 170 direct files until more are requested.

- Shipped `pihti-dedup` 0.6.1: Catalog is now the landing view, including for
  `lab pihti`, and normal tab changes no longer expire a ten-second cache and
  hash the complete CAD tree again. The viewer persists a compact inventory
  under gitignored `.pihti-dedup/`, validates current path/size/mtime metadata,
  and reuses SHA-256 values across Catalog, Duplicates, vendor-scope changes,
  and server restarts. Only new or changed files are hashed; the explicit
  Duplicates Refresh still performs a complete verification. The metadata walk
  itself stopped resolving every already-contained path, reducing the live
  workspace check from about 0.69 s to 0.14 s; after a warm cache and simulated
  restart, both main views rendered in about 0.19 s instead of Duplicates taking
  about 1.8 s to rehash the archive.

- Shipped `pihti-dedup` 0.6.0: the CAD files Inventor never embedded a thumbnail
  into now have previews. About 250 files in this workspace â€” 166 STL, 57
  STEP/STP, 22 3MF, 6 DWG â€” showed a grey placeholder in the catalog, the part
  page, and the duplicate rows. STL, STEP, and 3MF are now rendered by an
  in-house numpy z-buffer rasterizer (STEP tessellated through the optional
  `cascadio` extra, staged via an ASCII temp path because OpenCascade cannot
  open a non-ASCII filename), and a DWG reuses the preview AutoCAD already
  stored inside it. Rendering never raises: anything unreadable falls back to
  the same neutral placeholder as before, and an install without the optional
  `preview`/`step` extras degrades to placeholders rather than failing. Because
  a STEP render costs seconds, results are cached on disk under gitignored
  `.pihti-dedup/previews/`, keyed by path, modification time, size, render size,
  and a renderer version, and a new `pihti-dedup warm-previews` builds the whole
  workspace in one pass. `/preview/...` is now exempt from the blanket
  `no-store` header and revalidates by ETag instead, so a browser stops
  refetching hundreds of images per catalog visit. DXF remains uncovered: it
  stores no raster to unpack.

- Shipped `pihti-dedup` 0.5.0: notes are shown rendered instead of as raw text.
  Sidecar prose on a part page, the folder page's note, and an authored folder
  note in a catalog section are rendered server-side with `python-markdown` â€”
  tables, fenced code, and sane lists, the same engine family as the MkDocs
  site â€” and the raw textarea moved behind an "Edit raw text" toggle beside it.
  The token-protected save flow is untouched, so the file on disk is still
  exactly what the owner types. Catalog section excerpts are reduced to plain
  text before truncation, so `**bold**` reads as `bold` in a header; a
  *generated* index is deliberately not rendered on the catalog, because it is
  the same file list the thumbnail grid below already shows. Because these are
  files that arrive through student pull requests, the renderer escapes raw HTML
  instead of executing it, drops HTML comments, and strips link schemes other
  than http, https, mailto, and relative.

## 2026-08-05

- Shipped `pihti-dedup` 0.4.1: the folder-note editor was showing a generated
  `README.md`'s leading comment ("Do not edit by hand; re-run the script to
  refresh") right next to the editor's own invitation to edit and save it â€”
  the wording predated the 0.4.0 contract where editing (by hand or through the
  editor) claims the file as a manual note. The catalog and `/folder/<path>`
  textareas now strip that leading comment block for display when the loaded
  README is still generated, reusing the same stripping `write_folder_note()`
  already applies on save, and both hint labels read "Generated index â€” edit
  and save to make it your folder note; the generator will then leave this
  file alone." `scripts/generate_readmes.py`'s own comment and blockquote got
  the same correction; the guard only matches the marker's first line, so all
  existing generated READMEs â€” old or new wording â€” are still recognised and
  never rewritten.
- Shipped `pihti-dedup` 0.4.0: renaming a CAD file now comes with the memo it
  needs. A new where-used index reads the UTF-16LE reference strings embedded in
  every `.iam`/`.idw`/`.ipn` and answers "which documents name this file?" for
  the whole workspace in well under a second. The part page renames a file in
  place â€” extension enforced, sidecar carried along â€” and refuses a new name
  that already exists anywhere in the workspace. When the *old* name survives
  elsewhere, the rename stops and names the assemblies that would silently
  rebind to the wrong file, because `UsingUniqueFilenames=Yes` gives no dialog
  in that case; proceeding takes an explicit second confirmation. Every rename
  appends to the Git-tracked `.agents/rename-ledger.jsonl`, and a new `/renames`
  page turns it into a worklist: old â†’ new, the folder and full Windows paths
  with copy buttons for Inventor's resolve dialog, the referring assemblies as a
  checklist, a clear "Inventor will ask" versus "Inventor will NOT ask" split,
  and a settled toggle written back to the ledger. Folder notes arrived on the
  same release: each catalog section and a new `/folder/<path>` page read and
  edit that folder's own `README.md`, showing an excerpt in the section header,
  and `scripts/generate_readmes.py` now treats the absence of its own marker as
  proof of a manual edit so a saved note can never be overwritten. The catalog
  rail was rebuilt around the owner's rejection of inner scrolling: the scan
  card is pinned at the top and 99 flat folders became a collapsible tree with
  aggregate counts and remembered expansion. Renames are plain filesystem moves
  and nothing is committed automatically.
- Shipped `pihti-dedup` 0.3.0: the viewer now reads Inventor documents directly.
  A pure-Python MS-OLEPS parser extracts iProperties and the preview image that
  Inventor already embeds, with no Inventor, COM, or Windows API involved. Every
  duplicate member row, a new `/catalog` thumbnail grid, and a new `/part/<path>`
  page show that preview, so same-name collisions can be triaged visually. Part
  pages report part number, description, material, designer, subtype, and the
  saving Inventor build, flag a Part Number that disagrees with the filename, and
  withhold mass properties unless Inventor's own validity flag vouches for its
  cached values. Added portable metadata sidecars â€” `<cad filename>.md` with YAML
  frontmatter plus prose â€” seeded from iProperties one file at a time in the
  viewer or in bulk with `meta seed --dry|--apply`. Sidecar writes reuse the
  localhost-and-token boundary, refuse frontmatter that does not parse, and are
  never committed automatically.
- Quarantined 41 confirmed byte-identical copies from merged submission trees as
  a separate CAD cleanup: 40 merge-added PR #1 members and the individually
  reviewed `BoronProbe_2026/parts/B_probe_bearing_without_holes.ipt` member.
  Every removed path had a hash-identical surviving copy; recovery remains
  available from Git history and the local quarantine manifests.
- Shipped `pihti-dedup` 0.2.0: split the wide-screen review context across two
  stationary rails without internal scrollbars; added the established
  `2024-interactive-diagram` favicon; and added dry-run plus guarded, recoverable
  quarantine for exact copies introduced by merged PRs. Member rows now show
  modified time and valid Windows paths, exact-byte members have an individually
  confirmed Delete-to-quarantine action, and `*.newVer.ipt` pairs are separately
  characterized without asserting unproven Inventor provenance. Following
  Paperlib's duplicate-session precedent, all review filters now survive delete,
  rescan, and reload; fragment refreshes preserve the visible group and scroll
  position, while success uses a non-layout-shifting toast. Added a fleet-style
  `README_SHORT.md` cold-start route and clarified the authoritative rule order.
- Shipped `pihti-dedup` 0.1.1: corrected the viewer to the fleet/Paperlib shell,
  kept the right rail stationary, moved counts into actionable rail filters,
  added project-folder and local merged-PR analysis, and changed copy behavior
  from whole groups to one member path at a time.
- Shipped `pihti-dedup` 0.1.0: read-only filename-first scanning, Flask review
  UI, portable JSON/CLI output, opt-in Pack-and-Go scope, and compatibility with
  the earlier `scripts/find_duplicates.py` reports. This version labels the tool,
  not the CAD archive. Registered it with lab-cli as `lab pihti`.
- Merged PR #3: non-rotating PIHTI/boron-probe variants, three bearing-support
  design, rear welding spacer, machining drawings, and related component updates.

## 2026-07-09

- Merged PR #2: bellows clamp/linear-guide assembly and its Pack-and-Go workspace.

## 2026-06-22

- Added read-only SHA-256 duplicate inventory tooling, safe cleanup guidance,
  boron-probe integration notes, and Hayashi archive inventories.

## 2026-06-14

- Merged PR #1: initial 2026 boron-probe design and PIHTI integration assemblies.

## 2026-05-22

- Established the curated PIHTI repository front door, generated assembly index,
  MkDocs documentation, and CERN-OHL-W-2.0 licensing.
