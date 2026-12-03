# PCB imports and print-tested enclosure patterns

Start electronics packaging from its real design source and the owner's proven
printed hardware. This is required reading for PCB imports and enclosure edits.

Also read the dedicated [CAD and FDM guide](../docs/contributor/cad-fdm.md).
OrcaSlicer is the owner's normal slicer. Agentic design covers CAD and digital
verification. Test printing is final owner/operator validation, not a required
agent step. A later physical result is an additional data point for a subsequent
revision. Keep that boundary explicit in handoffs. The owner deferred the repaired
Hall rear's actual Orca/physical trial for later on 2026-12-03.

## Find the source and tools first

Read Fleet's current `MAP.md`, then the owning repository's `AGENTS.md`, board
document and export implementation. `labkeeper-boards` owns the current head,
front panel and ESP32 breakout. `lab-instruments` owns the instrument catalogue
and PCB booklet; PIHTI owns the mechanical packaging. These repositories live
under `<Dropbox>/20-Code/`; do not recreate their tools or duplicate their source.

For LabKeeper, inspect `gen/project.py` and `gen/fab.py`. The board source is
`boards/<board>/<board>.kicad_pcb`; the release STEP is zipped in `fab/`.
Record the board revision, source commit/hash, selected origin, export options,
missing-model messages and any documented component proxy before importing.
Ordered Rev A geometry must not silently become a later board revision.

KiCad 9's own bundled Python carries `pcbnew`; the board repository documents
its environment. Do not try to install pcbnew into PIHTI's dedup environment.
The existing fab command regenerates manufacturing outputs as well as docs;
read it before running it. Export a saved PCB directly when only a richer
mechanical STEP is needed. Do not regenerate the board, routing or Gerbers as a
side effect of an enclosure task.

Keep trial exports and import fixtures outside Dropbox. Promote the verified
STEP and its source provenance into the enclosure folder for the final linked
Inventor import. The linked source must resolve to that durable repository path.

## Preserve the actual PCB export

KiCad exports colored STEP with board, components and optional mask, silkscreen
and copper detail. Use that capability rather than reconstructing the PCB from
grey envelopes or converting a shape-only intermediate back to STEP.

Installed KiCad 9 CLI options were checked on 2026-12-01. Resolve the executable
from the owning board repository and check its local help on another version.
An appearance-rich export uses these options, with task-specific absolute paths:

```powershell
& $kicadCli pcb export step --subst-models --no-dnp --drill-origin `
  --include-soldermask --include-silkscreen `
  --include-pads --include-tracks --include-zones `
  --output $stagedStep $savedPcb
```

The current `labkeeper-boards/gen/fab.py` export uses `--subst-models`,
`--no-dnp` and `--drill-origin`; it does not currently request those optional
layers. An existing release STEP and a new detailed export are different
artifacts: record the choice. Review missing/substituted models even when an
output file exists. Do not enable `--fuse-shapes` for the curated PCB model.

Keep the original STEP beside the uniquely named Inventor import. Use the
native multibody import recipe in [inventor-how-tos.md](inventor-how-tos.md).
Preserve component separation and source face/body colors; a whole-part grey
or green override is not a replacement for mask, pads and component appearances.
Geometry-only Open Cascade readers/writers can lose STEP presentation data;
use XDE/STEPCAF when a conversion must retain names and colors, and verify it.
Use transient simplified solids only for analysis; retain the detailed model
as the assembly's displayed PCB.

The laminate and physical components must be valid solids. Mask and silkscreen
are intentionally flat faces in KiCad's export, so sheet count alone is not a
failure. Verify representative bodies, board outline/thickness, mounting holes,
connector locations, pin tails, and source/import colors and layers. Do not
fuse all components or knit all surfaces into a single grey lump to satisfy a
solid-count check. A known inaccurate vendor sensor needs a documented local
correction to that component, preserving the rest of the imported PCB.

## Learn from the owner's successful printed parts

Inspect the actual feature trees, sections, parameters and assembly seats before
making a variant. The owner has repeatedly printed and tested these parts:

| Reference in this workspace | Pattern to preserve |
| --- | --- |
| `ElectronicsBox/esp32-ambient-logger/temp-logger-shelf-v2.ipt` | Red plate with rounded outline, edge breaks and tapered roots beneath PCB mounting bosses. Measure each boss height and pilot from this model. |
| `ElectronicsBox/modular-sensor-box/sensor-box-upper-mount-spacer.ipt` and `sensor-box-lower-mount-spacer.ipt` | Green rounded rectangular posts, axial M3 rod clearance and transverse direct-plastic panel screw pilot. Preserve flat panel screw seats and driver access. |
| `ElectronicsBox/esp32-ambient-logger/shaft-20mm-squareipt.ipt` and `shaft-15mm-squareipt.ipt` | Rounded-square plain spacers where no panel attachment is required. |
| `ElectronicsBox/modular-sensor-box/sensor-box-front-panel.ipt` and `sensor-box-back-panel.ipt` | Removable panel returns/ears, tested USB/SD apertures and edge finishes. |
| `ElectronicsBox/esp32-current-logger/LK-TC-logger-display-face.ipt` and `LK-TC-logger-display-sleeve.ipt` | Working controls, original retaining ring bearing and continuous sleeve interface. |
| `ElectronicsBox/TempController-v2/tc-back-panel-150W.ipt` | Print-tested XT60 flange/body seat and fastening, including the `XT60`, `Hole7`, `Fillet6` and `Fillet7` features. Inspect the actual cut and seats before adapting them. |

Use those sections and feature choices as design inputs, not just their colors.

Check the complete mating connector stack against the physical build even when
KiCad omits a socket or module model. The Hall front's female socket is 8.5 mm
high and its male-strip insulator is 2.54 mm: the nominal board gap is 11.04 mm,
not 2.54 mm. Include the full mating pins, solder tails, supports and matching
screw lengths. A bare-module STEP and a count of healthy solids cannot establish
that spacing. Verify hole centers in the exact active model state too; the
shared OLED's Primary and headerless states once applied different hole moves.
Use the checked Hall-specific references rather than altering the shared source
to make one assembly appear to fit.

A simple front must actually mount the OLED. On 2026-12-03 the owner selected
his exact original printed insert and surround while waiting for the front PCB.
The selected Hall front restores that tested interface; do not replace it with
the later integral-post redesign or extended socketed bezel. Both alternatives
remain native history. Preserve the original M2 × 4 OLED attachment and fit.
For future PCB options, size the finger caps against the final bezel as well as
the switch: a mechanically captive cap still needs an accessible finger face.

For the Hall XT60, use the actual Temperature Controller fastening as reference:
two M3 × 8 countersunk screws, not long button screws. The current rear has
open-top 6 mm AF seats for 5.5 mm M3 nuts and projects 3.2 mm inside. Nuts drop in
from inside; hex walls stop rotation. The owner rejected the earlier roofs in
the slicer because their circular perimeters would start unsupported. Do not
bring back bridged nut-pocket roofs or the superseded 16 mm insert posts. Check
both printed clearance and the nut insertion direction; a closed mesh and a
native collision pass do not establish a printable pocket.

`stl/hall-current-logger-65mm/` is the only selected logger print folder. The
owner explicitly removed the superseded variants; use Git history rather than
creating another confusing print-folder snapshot. Preserve useful automation
source in `scripts/inventor/hall_logger/` and keep trial outputs outside Dropbox.

Reuse unchanged files. Create a uniquely named variant only for geometry that
must differ; expose meaningful lengths, thicknesses and pilots as named
dimensions. Preserve the wire gap deliberately. Direct plastic screws and a
replaceable printed post are the owner's chosen fastening method here.

When adding a layer, complete the four corner stacks with the same post family
and add front/back screw stations where the larger panels require them. Keep
their fasteners inside the sleeve. Model the whole sandwich, both panels and
their hardware together; verify plate seats, rod engagement, screw engagement,
access and independent panel removal. An isolated added-layer preview is not
evidence that the enclosure assembly is complete.

Let a full mounting plate act as the structural sandwich member. Do not retain
a redundant frame and small shim spacers beside it. Adapt the proven main posts
to meet it directly, preserving the existing panel screw stations and native
relationships. Keep feet at named offsets from the final outer edges when the
enclosure grows; a fixed distance from the symmetry axis leaves them too far
inboard. Verify this by a temporary size change and restore the intended size.

Name the enclosure and its modules for the instrument being built. The Hall
current logger uses `Hall-current-*.iam`; the shared original TC logger files
retain their thermocouple names. Rename through Inventor and check every parent
reference before removing retired paths, then record the rename ledger.

Center the display/PCB/button group on the final panel width. Revise the native
outline and its functional features as one continuous panel; do not tack on a
blank slab, padding or an unrelated extra body. Preserve the established fit
and use print-oriented tapered boss roots, fillets and chamfers from the proven
parts. A collision-free assembly alone does not establish FDM quality. Verify
bed orientation and printable geometry, then state that the new variant still
needs its own physical dry-fit.

Inspect the relevant existing enclosure families before drawing a new connector
mount, nut capture, boss or opening. The archive contains the owner's manual,
repeatedly print-tested solutions; searching only the current task folder is
insufficient. For the current box, keep only the intended XT60 current input and
the working USB/SD access; remove donor weather-sensor openings. Reuse the
TempController XT60 interface, including its edge finishes and fastening seats.

## Failure recorded on 2026-12-01

The first current-head layer stitched the grey reference shells together, used
round spacers and a padded off-center front face. The owner rejected those
choices. Healthy COM statuses and a collision pass did not validate source
fidelity, the established post design, centering, or printability. Do not repeat
that workflow or describe it as an appearance-preserving PCB import.
