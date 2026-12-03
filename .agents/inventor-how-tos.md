# Inventor automation how-tos

Verified with running Inventor 2027.1 from October 8 to November 19, 2026. These recipes
supplement AGENTS.md. Old occurrence names, face indices and dimensions must
be checked against current geometry, not copied blindly into an edited model.

## Working preference and starting checks

Queezz prefers background COM work over mouse/keyboard automation. Use the
existing external `~/.venvs/pihti-dedup` Python environment and its `comtypes`.
Read the available Computer Use skill before Windows automation, as required
by that skill. Do not create a repository venv for CAD work.

For a how-to, handoff, or commit of existing files, work from the saved files
and session evidence. Treat any live Inventor command as owner activity unless
the current operation launched it. An `Archon:Render` command can be an active
owner render. Stopping it while diagnosing an export interrupted the owner's
render and Inventor session. Save the native drawing before starting a PDF
export so a translator delay leaves the native changes on disk.

Record Git status, affected documents' dirty states, initial relationship
health, occurrence transforms, grounding and flexibility. Verify PIHTI.ipj
before opening CAD. Select documents by full path: the owner changes tabs
while we work, and display names can collide.

```python
from pathlib import Path
import comtypes.client

app = comtypes.client.GetActiveObject("Inventor.Application", dynamic=True)
workspace = Path.cwd().resolve()  # run from the repository
assert Path(app.DesignProjectManager.ActiveDesignProject.FullFileName).resolve() == (
    workspace / "PIHTI.ipj"
).resolve()
target = (workspace / "bellows-probe/sliding-assembly.iam").resolve()
doc = next(d for d in app.Documents if Path(d.FullFileName).resolve() == target)
```

Sandboxed access to the owner's running COM object failed on this host when
the same scoped owner-context command succeeded. Use a justified tool
escalation when needed; do not infer that Inventor is down from the first
failure. A later owner-context operation-unavailable failure coincided with
no running Inventor process. Distinguish those observations; never kill or
restart Inventor speculatively. Documents may also disappear if the owner
closes them during work; recheck the intended target.

`Documents.Open(path, False)` opens invisibly, **not read-only**. Opening an
already loaded invisible document with `Open(path, True)` made it visible
when `Activate()` alone failed. For guarded rename repair, reuse
[inventor_session.py](../src/pihti_dedup/inventor_session.py) and its existing
workflow instead of building an alternate reference-rewrite path.

## Doctor review before final saves and exports

Use the catalog's **Doctor** and **STEP mirror** as part of every CAD review;
do not wait for Kuzmin to point out warnings in a screenshot.

1. Before editing, inspect findings for the target parts/assemblies and their
   referrers. Record the baseline, including deferred "Doctor later" entries.
   The STEP mirror CLI offers a saved-file preflight:
   `python -X utf8 -m pihti_dedup step-mirror status .`. It reports mirror
   readiness, not a complete native feature/relationship health check.
2. Before the final native save, check loaded reference descriptors and
   feature/relationship health through the existing guarded Inventor session.
   Keep the initial document ownership and dirty-state record. Resolve issues
   affecting the work instead of exporting around them.
3. After saving, refresh the catalog scan and review Doctor and STEP mirror
   again, including the affected parents. The catalog reads saved files and
   cannot validate unsaved edits. Reopen cleanly when needed and verify that
   references resolve and intended constraints/features remain healthy.
4. Before publishing exports or committing, confirm that affected findings
   are resolved. Report any genuinely unresolved finding with its actual
   missing name, affected assembly and evidence; do not mark it deferred just
   to obtain a clean screen. Note unrelated pre-existing findings separately.

An embedded filename is evidence to investigate, not proof of a broken native
reference. Inventor files are OLE containers with non-contiguous sectors.
The raw byte scan invented `leeve-6.ipt` and a garbled washer name by scanning
across physical sector boundaries. `whereused.extract_filenames` now reads
logical OLE streams first, recovering the real sleeve and washer names.
Preserve real missing-reference checks and investigate extraction bugs at
their source. Use the existing Doctor "Recheck Inventor" verification only
when native evidence supports a fossil reference; do not manually suppress
unverified names or edit binary CAD strings.

These checks do not authorize interrupting an owner render, stopping a live
command or closing owner documents. For documentation-only work, use the
saved catalog evidence without opening Inventor.

## Units, COM collections and proxies

After removing or replacing a feature, inspect its profile sketches and their
consumers. Delete task-obsoleted sketches with no remaining consumers; hiding
them leaves an unfinished feature tree. Retain shared sketches that still drive
live features. Check consumed status and visibility before the final save:
healthy feature statuses alone do not detect an orphaned sketch. Removing the
Hall shelf's MAX posts once left visible `Sketch7` behind; its native deletion
was verified to leave the solid unchanged.

For submission reference repairs, prefer `document.Save2(False)` after native
health checks: it saves that document without recursively saving referenced
parts. An assembly `Save()` during the 2026-11-21 Kawabata intake also migrated
the unchanged shared M3×8 screw. Its geometry was independently proved unchanged
by zero-volume OpenCascade differences in both directions, but the resave was
unnecessary. A pending Save Copy As dialog can leave the API able to read
descriptors while saves/closure stall. Inspect the actual dialog only with the
owner's current UI permission; do not keep issuing saves or stop active commands.

Native length values and coordinates are centimeters: 15 mm is 1.5 and
100 mm is 10. Angle values use radians. Prefer expressions like `"100 mm"`.
Use parameter `.Value` for arithmetic rather than parsing locale-formatted
expressions, which can contain decimal commas.

Collections expose `.Count`, not Python `len()`. Native occurrence collections
supported `ItemByName`; nested `SubOccurrences` did not here, so iterate and
match there. `hasattr()` can propagate comtypes `NameError`; catch access
failures explicitly when investigating optional COM members.

This by-reference output recipe worked for occurrences and nested proxies:

```python
import ctypes
from comtypes.automation import VARIANT, VT_BYREF, VT_DISPATCH, IDispatch

def geometry_proxy(occurrence, native_geometry):
    raw = ctypes.c_void_p()
    output = VARIANT()
    output.vt = VT_BYREF | VT_DISPATCH
    output._.c_void_p = ctypes.addressof(raw)
    occurrence.CreateGeometryProxy(native_geometry, output)
    return comtypes.client.dynamic.Dispatch(
        ctypes.cast(raw, ctypes.POINTER(IDispatch))
    )
```

`geometry._comobj.GetTypeInfo(0).GetDocumentation(-1)[0]` exposed runtime types
such as Plane, Cylinder, Circle and Arc3d. Inspect every SurfaceBody: the CF70
tee has four. Inspect plane normals/root points, cylinder axes/radii and
circle centers. Actual face orientation also depends on `IsParamReversed`.
Revalidate face/edge indices after edits or replacement with another revision.

## Coordinate frames and moving a constrained carriage

A nested occurrence proxy's Transformation was in its containing parent
context. Flexible instances can differ from the source document and from
other parent instances. Compare bearing orientation relative to its carriage;
different carriage travel positions can be legitimate.

```python
# Native point -> assembly context
point.TransformBy(occurrence.Transformation)

# Assembly-context point -> native part frame
inverse = occurrence.Transformation
inverse.Invert()
point.TransformBy(inverse)

# Component B expressed in component A's frame
relative = component_b.Transformation
inverse = component_a.Transformation
inverse.Invert()
relative.PreMultiplyBy(inverse)
```

Cache matrices before looping over cells. Dynamic indexed assignment
`matrix.Cell[2, 4] = value` did not reliably change translation here. Use
`SetTranslation(vector, False)` to retain rotation, then assign the matrix.

For a constrained carriage, ground its driving nut **before** assigning the
transform. Moving first and grounding afterward let the solver discard the
requested position. This verified trial moved the carriage 10 mm:

```python
transaction = app.TransactionManager.StartTransaction(doc, "Trial carriage motion")
try:
    driver.Grounded = True
    matrix = driver.Transformation
    matrix.SetTranslation(app.TransientGeometry.CreateVector(
        matrix.Cell(1, 4), matrix.Cell(2, 4) + 1.0, matrix.Cell(3, 4)
    ), False)  # this model's travel axis; native cm
    driver.Transformation = matrix
    assert doc.Update2(False)
    # Measure actual carriage displacement and relative fastener poses here.
finally:
    transaction.Abort()
```

Measure again after abort/update. Trial solves sometimes changed free travel
poses in flexible parents. Restore recorded positions through the driver,
then restore its original grounding. Never leave temporary grounding in place.

## STL exports for printing

Put requested printable STL files under `3D-printing/`. Keep native design
files in their hardware folder and link to the printable file from the
design notes. Give the user the final print-folder link. Avoid duplicate
STLs with the same filename in the hardware and print folders. Check native
references before relocating an existing export, as required by AGENTS.md.

**Do not accept Inventor's default STL tessellation without checking it.**
`Document.SaveAs(path, True)` produced a visibly faceted Ø160 ring with only
1,822 triangles. Correct units and bounds did not prove adequate resolution.
Choose explicit fine settings and inspect the resulting curves. Inventor's
translator settings are documented in
[Autodesk's translator options](https://help.autodesk.com/cloudhelp/2027/ENU/Inventor-API/files/TranslatorSettings.htm),
but their STL quality controls must not be assumed to use the same units or
values as Open Cascade's deflection arguments below.

### Verified fallback using a saved solid STEP

If a current solid STEP already exists, finer tessellation can run entirely
from disk using the external `pihti-dedup` environment's Open Cascade bindings.
Do not open Inventor just to change mesh resolution. Confirm the STEP matches
the intended native revision and check its dimensions. Retessellating an
existing coarse STL does not recover its original curved surfaces.

The following worked for `PLD/jis80-glass-115-retainer.stp`:

```python
import math
from pathlib import Path
from OCP.STEPControl import STEPControl_Reader
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.StlAPI import StlAPI_Writer

source = Path("PLD/jis80-glass-115-retainer.stp")
temporary = Path("3D-printing/jis80-glass-115-retainer.fine.stl")
assert not temporary.exists()
reader = STEPControl_Reader()
assert int(reader.ReadFile(str(source))) == 1
reader.TransferRoots()
shape = reader.OneShape()
mesh = BRepMesh_IncrementalMesh(shape, 0.005, False, math.radians(1), True)
mesh.Perform()
assert mesh.IsDone()
writer = StlAPI_Writer()
writer.ASCIIMode = False
assert writer.Write(shape, str(temporary))
# Validate this temporary mesh before replacing the final printable STL.
```

Here the imported geometry is in millimetres: `0.005` is **absolute linear
deflection in mm**, `False` disables relative deflection, and the angular
deflection is **1 degree in radians**. These are verified fine settings for
this retainer, not Inventor-native centimetre values or universal tolerances
for every model. Choose tolerances appropriate to the part and print process.
STL itself has no units; validate the actual coordinates in millimetres.

### Verification before publishing

- Load the exported mesh independently, for example with
  `pihti_dedup.mesh_render.load_stl`, and compare its bounds with the intended
  model dimensions. Record the triangle count and file size.
- Inspect rendered curves or the slicer preview, including mounting holes and
  glass recesses. Triangle count alone is not a quality criterion.
- Check mesh topology. In this case, welding coordinates rounded to
  0.00001 mm and counting undirected triangle edges found exactly two
  incident triangles at every edge. This checks closed manifold edges;
  it does not by itself prove absence of self-intersections or correct shape.
- Where useful, measure chord error against the source radius:
  `error = radius * (1 - cos(max_segment_angle / 2))`. Measure adjacent
  angular samples on the actual circular boundary, not arbitrary triangulation
  diagonals across a planar face.
- Replace the final STL only after these checks pass. Record export settings
  and verification in the design notes/handoff, and tell the user to reload
  an already imported slicer model when replacing a file at the same path.

The refined retainer had 60,552 triangles (3,027,684 bytes), 720 segments on
its outside circle and maximum outside chord error of 0.000762 mm. Bounds
remained 160 × 160 × 13 mm. Those are evidence for this export, not minimum
triangle counts to enforce on unrelated parts.

Evidence: [JIS80 retainer and mesh refinement](log/2026-11-19-jis80-glass-retainer.md).

## FDM bridge steps and digital verification

Read the dedicated [CAD and FDM guide](../docs/contributor/cad-fdm.md) for
print-oriented work. OrcaSlicer is the owner's normal slicer. Agentic design
covers CAD, digital geometry checks and slice/toolpath review. Physical test
printing is the final owner/operator validation stage, not a required agent
step. Results supplied later are additional data points for a subsequent
revision. Another slicer is an auxiliary diagnostic, not the owner's Orca profile.

The Hall rear's failed print on 2026-12-03 exposed a missing manufacturing feature:
the final opening was copied, but the donor's stepped bridge landings were not.
Healthy features and a closed STL did not detect it.

The tested `TempController-v2/tc-back-panel-150W.ipt` uses **join** operations
`Extrusion19` (0.6 mm) and `Extrusion20` (0.3 mm), sharing `Sketch25`. Their lower
faces lie at source Z = 2.4 and 2.7 mm; closure completes at 3 mm. The earlier
Boolean crop of Z = 3–6 mm excluded these steps. Read feature operations and
sections, not just names or the final contour.

Align the copied seat through the actual shared connector's installed frames:

```python
donor_connector_to_panel = inverse(donor_panel_pose) @ donor_connector_pose
donor_to_target = target_connector_pose @ inverse(donor_connector_to_panel)
```

Native matrices use centimetres. Convert their translation column to millimetres
before combining with a millimetre STEP/print transform. The Hall repair copies
the donor's complete negative over source Z = 1.4–4.4 mm, preserving both bridge
stages in the unchanged 3 mm panel. Profiles are unscaled; connector and M3 × 8
countersunk screw poses stay fixed. These coordinates are measured examples,
not defaults for another part or remembered face indices to reuse blindly.

The source inspection, copy, layer and path scripts are preserved under
`scripts/inventor/hall_logger/`. `verify_bridge_layers.py` checks 14 mesh sections
against the donor (maximum checked area difference about 0.0011 mm²).
`review_bridge_gcode.py` finds five unsupported nearly closed perimeter paths
before and zero after at the first closure, allowing a seam gap up to a line
width. The auxiliary Prusa check retains a bridge-anchor warning; it is not
reported as a clean slicer or physical-print pass. See the dedicated guide for
the failed print and diagrams. The owner deferred the actual Orca and physical
trial for later; record that pending work separately from CAD/mesh checks.

## Workspace fasteners and independent copies

Check `occurrence.Definition.Document.FullFileName`, not the browser label.
The missing-on-another-PC M10 bolts pointed to a machine-local Content Center
cache. Their replacements point under ContentCenter/Fastners.

- Compare geometry and relationship use before replacement. Matching internal
  identifiers and volume supported the copied M10 replacement; they are not
  universal proof of interchangeability between arbitrary parts.
- `occurrence.Replace(path, False)` preserved each installed M10 joint and
  exact transform. Inventor automatically renamed the occurrences, so old-name
  lookup failed. Keep the object or reacquire by its new name. Preserve names
  explicitly when later steps depend on them, after checking uniqueness.
- Delete loose duplicates only after verifying they have no relationships and
  that installed replacements work. Verify count, poses, joints and saved paths.
- Track the actual source with Git. Dropbox folder placement does not prove
  transfer completion to another computer.

`source.SaveAs(new_path, True)` makes a separate copy. Refuse an existing
destination. Copy both the assembly and every dependent part whose geometry
will change; an assembly copy alone still shares its parts. Reuse unchanged
flanges. Set distinct part numbers and verify preserved originals by hashes
or unchanged Git state when preservation is requested.

After native SaveAs, verify both the new file on disk and the actual document's
full path; a printed success message is insufficient. During the Hall rename,
four modules changed path directly, while two parents required Save Copy As,
native descriptor repair, and a fresh reopen. Preserve the current document's
complete state in the new native file before retiring its old path. Verify all
saved parents and record the rename ledger before removing old files. Reacquire
documents by immutable full paths while closing: closing a parent can close
its dependencies automatically and invalidate cached COM document objects.

Measure requested physical faces rather than assuming a length parameter
means overall length. The 65 mm nipple has 65 mm outer-face spacing but a
62.6632 mm copied tube; the original nipple remains 114 mm.

To change a fastener size everywhere one file is used, save the loaded part
under the new name with `doc.SaveAs(new_path, False)`, not as a copy. Every
loaded assembly that referenced it now points at the new file, so constraints
and transforms are untouched, and the old file stays on disk for other users.
Then edit the ISO 4762 template's user parameters (`GD`/`NND`/`THREADDIA`,
`PTC`, `KOD`, `KOH`, `SW`, `INTI`, `NLG`, `GEL`). Reset the cosmetic thread with
`ThreadFeatures.CreateStandardThreadInfo(False, True, type, "M6x1", "6g")`
assigned to `ThreadFeature.ThreadInfo`; a stale `M5x0.8` left the thread
feature sick. A Content Center part keeps `IsContentMember` but still accepts
the parameter edits, as M10 × 30 → M8 × 35 did. Save the modules that now
reference the new file.

Name fastener occurrences by size, length, head and job, so the browser
reads as a parts list: `M5x40 cap screw - SBI block 3`,
`M6x16 low-head cap screw - rail 12`, `M6x35 hex bolt - bypass branch 4`.

Evidence: [M10 replacement](log/2026-10-22-workspace-m10-bolts.md),
[independent nipple](log/2026-10-22-cf70-nipple-65mm.md),
[bellows clamps and hardware](log/2026-11-17-bellows-clamps-feet-hardware.md).

## Rigid joints and reliable origins

The following worked with geometry proxied into the edited assembly and
intent points supplied in their parts' **native** coordinates:

```python
definition = assembly.ComponentDefinition
origin_one = definition.CreateGeometryIntent(face_one_proxy, native_point_one)
origin_two = definition.CreateGeometryIntent(face_two_proxy, native_point_two)
joint_definition = definition.Joints.CreateAssemblyJointDefinition(
    102401, origin_one, origin_two  # measured kRigidJointType
)
joint_definition.FlipOriginDirection = True  # inspect/test for this geometry
joint = definition.Joints.Add(joint_definition)
assert assembly.Update2(False)
```

Flip flags are geometry-specific. Trial directions and assert the intended
shaft or seal axis with a dot product. FlipAlignmentDirection reversed clocking
by 180 degrees in the tee work. Check flange holes and handle space rather
than forcing an arbitrary branch angle. `joint_definition.Gap` accepted a
numeric cm value; its sign depends on the chosen origin orientation.

A supplied intent point does not guarantee the inferred joint origin. An
arbitrary clamp planar face produced lateral displacement; a centered circular
edge gave a concentric origin. Inspect resulting joint origins and component
transforms, not just healthy status. An origin gap need not be a physical
flange gap: the verified KF clamp uses -6.095 mm to reproduce its example's
adapter-local center (0,-40.767,0) mm. These are part-specific measurements.

Assigning a modified definition through `joint.Definition = ...` failed in
one clocking edit. Transactionally copying with `.Copy()`, deleting the old
joint and adding the modified copy worked. Preserve names/counts, validate
and abort on failure; do not assume all joint types support every change.

## Taking an enclosure fit study into an editable assembly

Read [PCB imports and print-tested enclosure patterns](pcb-and-fdm.md) first.
KiCad mask and silkscreen may legitimately be sheet faces. Check the physical
board and component solids separately; do not stitch the whole PCB into one
body or require zero work surfaces to make a health check pass. Preserve the
original STEP's colors, layers and component identities through import.

Grounded occurrences are useful while trying a layout. For an approved edit, group the hardware by the unit a person can remove or assemble. Give each rigid subassembly one grounded datum component. Attach screws to their seats, drive modules from their mounting datums, and give moving controls their intended travel. Build a repeated rod with its nuts once, then place instances. Save a new empty IAM before adding shared components and use `Save2(False)` on the parent.

- Capture the installed transform and full model-state name of each occurrence before regrouping. For a module whose anchor has transform `A`, place a child at `inverse(A) @ child_world`. Place the module at `A`. On reopen, compose the transforms down the tree and check the working positions against the originals. For a hexagonal nut at a different wrench-flat angle, compare the transformed solids as well as the axis and seat.
- Use circular edge proxies with `AddInsertConstraint2` for concentric fasteners where suitable edges exist. Verify the seat offset and axis direction by checking the solved pose. On a threaded component with unstable edges, use its origin planes and center point. The logger rod used an axial seat, two center offsets and a clocking angle. One rod selected the opposite angular solution, which a post-solve transform check detected.
- Set travel limits on the axis that moves the part in its working direction. Move the button to each design position and measure its displacement relative to the PCB. Restore the rest offset, enable the minimum and maximum limits and the resting position, then close and reopen. The logger keys used 0.4 mm of modeled travel.
- Place an existing native part by its full document name, including the required model state. Apply installation orientation to the occurrence. For KiCad, keep the original STEP and import it directly with `ReferenceComponents.ImportedComponents.CreateDefinition`, `ReferenceModel = True` and `kImportedAsMultibodyPart`. Reopen and check the resolved STEP path, physical `SurfaceBodies` with `IsSolid`, appearance assignments, and the intended mask/silkscreen sheets. Compare positioned bounds, mounting holes and component solids with the original STEP. A check that only one solid exists can pass while physical components are missing or remain unresolved surfaces.
- For a face-down FDM panel, identify the retainer's bearing surface before changing the perimeter. Section the installed ring and intersect its flat back face with the panel face. On the TC logger the stock ring needs a continuous 1.60 mm band. A draft through that band removes its support. Increasing the sleeve depth aligned the groove with the full flat front while preserving the rear datum and sandwich mounts.
- Check removal separately from seating. Use the actual groove and ring section and include the nearby controls. A local rail sweep can establish a clear path, but removal force and corner flexibility need a physical sample. Slice the face in bed orientation and compare the support locations with the mounting ears.
- Save the assembly’s Home using an isolated document view. Set the camera eye, target and up vector, apply it and call `View.SetCurrentAsHome(True)` for fit-to-view. Reopen, change the camera, call `View.GoHome()` and verify the direction and framing. The Primary representation did not accept `SaveCurrentCamera()` in this assembly.

For a soldered display, measure the header pitch, insulator height and both pin tails separately. Check the mounting-hole pattern of the exact Inventor model state against the KiCad PCB. In the TC logger, the corrected OLED and its connector-equipped state have different hole positions. A separate DS1 header preserved the corrected pattern. Flat-ended tubular standoffs seat on the local copper or laminate. Section the installed solids at a screw and the pin row to verify those seats and both soldering clearances.

[TC logger fit, print and assembly evidence](log/2026-11-27-tc-logger-constraints-and-fdm.md)

## Cross-sections for assembly fit reviews

Use a dimensioned cross-section when the review turns on a hidden interface. Choose the plane by the question someone needs to answer, such as where a ring pushes, what sets a board's height, or how far a pin projects after soldering.

1. **Choose the cut.** Start from the saved assembly in its installed position and model state. Cut perpendicular to a bearing surface to show its width, or along a screw or pin axis to show the material stack. Check that the plane passes through each feature you label. If two features lie in different planes, use a second section and name its location.
2. **Draw the installed solids.** An orthographic cut keeps the two axes at the same scale. For the logger PNGs, we read the assembly STEP, composed the occurrence transforms down the tree, and intersected each component's tessellated triangles with one plane. Filling the closed contours per component preserved the through-holes and air gaps. Crop to the interface with enough of each surrounding part to explain how it seats.
3. **Make the section readable.** Give adjacent parts distinct flat fills and thin outlines. Carry over identifying colors such as the red ring. Title the view with the cut location and use a small legend. Place dimension arrows at the actual boundaries or centerlines. Label pitch, axial spacing and projected clearance by name, especially when two dimensions have the same value.
4. **Check what the section shows.** Take dimension values from the saved solids. For a bearing seat, measure the area shared by the two mating faces. For a clearance, check the minimum distance and any intersecting volume in 3D. To check a release route for collisions, sweep the local section along the proposed path. Removal force and printed fit need a physical sample. After an edit, regenerate the PNG from the revised assembly and check it at its intended display size.

**Retainer seat.** Cutting through the nearest button shows the 1.60 mm flat band that carries the ring load and the 5.60 mm projected distance to the button. The separate face-area check confirmed contact around the full perimeter. [Retainer fit measurements](log/2026-11-27-tc-logger-retainer-seat.md)

![Retainer bearing on the flat panel, sectioned through the left button](../ElectronicsBox/esp32-current-logger/TC-logger-retainer-section.png)

**OLED mounting.** The upper mounting row provides a single cut through both screw stacks and all four DS1 pins. The horizontal dimension measures pin pitch. The vertical dimension measures board spacing. Both are 2.54 mm in this assembly. The lower mounting lands sit on copper and were measured separately. [OLED fit measurements](log/2026-11-27-tc-logger-oled-mount.md)

![Upper OLED mounting row with flat spacers, through-screws and the DS1 header](../ElectronicsBox/esp32-current-logger/TC-logger-OLED-mount-section.png)

## Flexible assemblies, hierarchy and travel

Native promote/demote preserved joint geometry references during regrouping;
browser dragging could silently refuse. The reusable bearing unit was built
from one bearing and its existing bolts. Ground the bearing inside the master;
keep master instances ungrounded and rigid while the carriage stays flexible.
Do not rigid-group the sliding mechanism to hide a local bearing-roll problem.

Temporary single-bearing containers and native demotion preserved external
references while replacing bare bearings with bolted units. This needs a
scoped trial and pose checks, not a blind generic script. See the
[restructuring evidence](log/2026-10-08-reusable-bolted-linear-bearings.md).

Two bearings were upright in the source but rolled 180 degrees in the higher
flexible assembly. Side-plane constraints located them without locking roll.
Flushing the bearing unit's YZ origin plane to the carriage XY origin plane
at -35 mm in that geometry locked orientation while retaining travel. Rebuild
could not fix a degree of freedom still allowed by the constraints. See
[bearing orientation](log/2026-10-08-central-bearing-orientation.md).

Enable MinimumEnabled/MaximumEnabled before accessing new limits' parameter
expressions: disabled new limits returned None. Flange limits alone do not
prove surrogate geometry can reach them. Five 100 mm visual sections per
bellows were needed for 135–485 mm flange spacing. Test both compressed, both
extended and both mixed cases. Abortable trials disabled flange limits and
commanded mate offsets to measure exact endpoints; restore enabled limits
and poses afterward. See [bellows envelope](log/2026-10-22-bellows-travel-envelope.md).

## Fit examples, not universal fabrication specifications

| Connection | Verified recipe | Evidence |
| --- | --- | --- |
| CF70 tee to tapped adapter | Six local M6x25 hex bolts | [Tee hardware](log/2026-10-22-bypass-tee-fasteners.md) |
| CF70 through-hole adapter pair | Six M6x35 bolts plus nuts; two 12.7 mm flanges | [Branch hardware/clamp](log/2026-10-22-bypass-branch-bolts-kf-clamp.md) |
| Front pipe weld flange | Existing PALP/Prototype-PALP-CF70-34-hole-flange.ipt; pipe end at inner land, seal outward | [Weld flange](log/2026-10-22-mizuno-pipe-cf70-weld-flange.md) |
| SBI20FL block to carriage foot | M5 × 40 + M5 washer through a ±1.5 mm foot slot and a 15 mm spacer; 9 mm into the block's 12 mm through-tapped flange | [Bellows hardware](log/2026-11-17-bellows-clamps-feet-hardware.md) |
| Flange clamp | M6 × 20 from under the foot, 11.5 mm into a 12 mm M6 thread; M8 × 35 pinch across a 14 mm ear and 5 mm gap, 16 mm engaged | [Bellows hardware](log/2026-11-17-bellows-clamps-feet-hardware.md) |
| Nut saddle to rear foot | 2 × M5 × 45 into the 15 mm A6061 foot tapped through, 11.5 mm engaged; holds the ~0.45 kN bellows vacuum load by friction with 3–4× margin | [Bellows hardware](log/2026-11-17-bellows-clamps-feet-hardware.md) |

Measure current stacks and distinguish tapped from clearance holes. The weld
flange's 34 mm bore and pipe's 34 mm OD are a zero-clearance nominal CAD fit;
shop tolerance and weld preparation were not specified. The bellows surrogate
tubes are visual/kinematic stand-ins, not telescoping hardware to fabricate.

Aim for at least 2D thread engagement in aluminium. Get engagement from
occurrence `RangeBox` values in the assembly, not from nominal lengths. A
bellows under vacuum pulls with roughly atmospheric pressure times its
effective area; ICF114 bellows give about 0.4–0.5 kN on the drive.

## Save, validate and hand off

Relationship status 11778 was healthy; 11784 was suppressed in these sessions.
Compare active health against baseline; don't silently fix unrelated failures.
Update2(False) alone is insufficient: check references, actual gaps, axes,
requested behavior and parent contexts.

```python
old_silent = app.SilentOperation
app.SilentOperation = True
try:
    doc.Save2(False)  # this document, without an automatic dependent-file sweep
finally:
    app.SilentOperation = old_silent
```

Save2 alone is not guaranteed dialog-free; temporary SilentOperation helped
with the primary-view warning. Restore it. Record pre-existing owner changes
in saved documents. Do not SaveAll across dirty unrelated vessels. Updating a
flexible parent may mark it dirty; assess whether its save belongs to the task.

A visible native view supports `view.SaveAsBitmap(absolute_temp_path, width,
height)` for inspection with the image tool. Visibility is not proof of save
or reference resolution. Inspect saved references and reopen when appropriate
without discarding owner work. Embedded filename extraction supports, but does
not replace, native resolution verification.

Use native behavior checks for CAD and current repository gates for software.
The same-session Ruff and 525-test pass was reused for unchanged tooling during
the October 22 CAD work; an old test count does not prove today's tree passes.
If pytest's usual basetemp has Windows permission errors, use a fresh unique
machine-local temp directory rather than deleting or changing permissions on
an unchecked path. Record the actual result.

## Project templates and edge finishing

Use the [PIHTI Inventor templates](../PIHTI%20Templates/README.md) for new
documents. Pass the template path explicitly for automation. Part and assembly
templates use mm, g and s. Use the JIS IDW or DWG template for new drawings.

In a part transaction, select the current solid's exposed edges by geometry.
Add the plan corner rounds first, then select the updated outside perimeter
for the edge break. Verify feature health, overall dimensions, retained
seating and locating faces, and fastener access before saving. Regenerate the
referencing drawing and recheck the assembly positions affected by the edit.

## Part edits through COM

Codex-built parts often have sketches with no dimension constraints. Edit
their geometry directly and prove the result by measurement.

- Record the occurrence origins of the part in the top assembly before the
  edit and compare afterwards. The carriage feet grew from 238 to 246 mm by
  moving the end points (`SketchPoint.MoveTo`) at x = ±119 to ±123. The origins
  stayed put to 0.001 mm.
- Set `SketchCircle.Radius` to open a clearance hole: Ø6 → Ø6.6 for M6.
- Holes to slots: delete the circles, then draw each slot in the same sketch
  as two lines and two `SketchArcs.AddByCenterStartEndPoint` arcs that share
  the lines' sketch points. Then set
  `ExtrudeDefinition.Profile = sketch.Profiles.AddForSolid()`. The feature
  keeps its place in the tree, ahead of fillets and chamfers.
- `ExtrudeDefinition.SetThroughAllExtent(direction)` turns a blind pilot into
  a through hole. `Feature.Delete(False, False, False)` removes a feature and
  its sketch.
- A feature on a fixed work plane with no datum, such as the lead-screw
  flat, can be re-clocked. Read the plane's frame with
  `WorkPlane.GetPosition(origin, xAxis, yAxis)`, using three by-reference
  outputs as in the proxy recipe. Rotate the three about the shaft axis and
  call `SetFixed`. Check that the feature is healthy and the volume unchanged.
- Split a one-body, multi-lump part, such as the flange clamp with its 5 mm
  gap, into separately drawn pieces without touching the master:
  1. Create a new part from the PIHTI template.
  2. `ReferenceComponents.DerivedPartComponents.Add(CreateDefinition(master))`.
  3. Cut away the other side of the gap with a rectangle on the gap plane,
     extruded through all, symmetric.
  4. Check that the pieces' volumes add up to the master's.
  5. Put the pieces in an assembly, grounded at identity.
  6. Swap it in with `Occurrence.Replace(assembly_path, False)`. Codex's
     modules had no constraints, so the transforms carried over exactly.
- `SurfaceBody` has no `Lumps` property in this API, so count pieces by
  volume or by range, not by `Lumps`.

### Working inside the owner's open session

- `Documents.Open` returns the already loaded document when the owner has the
  assembly open. Edits then appear live in the owner's visible windows. Save
  the edited parts and the modules that changed. Never close the owner's
  documents. Check `Dirty` on every loaded document before finishing.
- A part edit can leave parent assemblies stale on disk. Opening the drawing
  then raises a modal "components … need to be updated" notice, which blocks
  the COM caller. Open with `SilentOperation = True`, or first open the top
  assembly, `Update()` it and save the parents that turn dirty.
- When a COM call hangs, look for a modal dialog. Enumerate Inventor's
  top-level windows (`user32` `EnumWindows`) and read them with UI
  Automation. Press the dialog's own button (`InvokePattern`) once you know
  what it is. Two seen so far: "Publish Inventor File to DWF" during an
  export inside a transaction, and the update notice above.

## Mechanical drawing review

Use [JIS B 0001](https://webdesk.jsa.or.jp/books/W11M0090/index/?bunsyo_id=JIS+B+0001%3A2019) for mechanical drawings and its references JIS Z 8311 for sheet layout and JIS Z 8317-1 for dimensioning. Use the repo's A4 metric format. Dimension mating spans directly and use a centerline to show symmetry. Use center marks for drilled patterns and a hatched section where it clarifies depths or seats.

Build drill, tap, counterbore, and countersink patterns with native Inventor Hole features driven by sketch points on the entry face. Check the entry and throat diameters and the cut direction on the solid. Compare the selected screw's seating cone at the intended installed height and test for interference. Actual head diameter at the chamfer is different from the theoretical seat diameter.

### House style from shop-accepted drawings

`Drawings-PDFs/` holds sets that were submitted to the shop and fabricated, made with the same JIS A4 template. Match them. The bellows set shows the before and after: [review](log/2026-11-16-bellows-drawing-shop-readability-review.md), [annotation pass](log/2026-11-16-bellows-drawing-annotation-pass.md), [second pass](log/2026-11-17-bellows-drawing-second-pass.md), [parts sheet](log/2026-11-17-bellows-parts-sheet.md), [subassembly breakdown](log/2026-11-17-bellows-subassembly-breakdown.md).

- The drawing number is the page number, and every sheet heading starts with it: `01   PARTS TO MANUFACTURE`, `04   TABLE PLATE`. A balloon number is the page to turn to, and cross-references read `No. 10`. A purchased part with no drawing of its own takes the number of the page that describes its machining, as the ASH125 wheel tap takes 03. Do not invent prefixes or codes such as `BP-MON` or subassembly letters; the shop cannot decode them. The set name goes on the line below the heading.
- Put one part on each sheet at the largest standard scale that fits. Top left gives the part number and name, then material, thickness for plate parts, and quantity. The title-block name field carries the part name.
- The first sheet is a shaded isometric with balloons and a parts list. Number each part to manufacture with its drawing number. Caption each subassembly view with its plain name and list its parts under the name, such as `FRONT CARRIAGE` over `05, 08 ×2`. The parts table keeps No., Part, Qty, Material and Stock. Each part sheet ends its Qty with where the part goes: `Qty: 6 (2 per carriage)`, `Qty: 2 (bed)`. Kuzmin's purchasing list is a reference sheet at the back, not the cover.
- Name the two parties plainly: **Kuzmin** buys and supplies; **工作室** (the machine shop) supplies stock and machines. Do not write "owner", "shop" or polite business Japanese such as 当方支給 or 御社手配.
- **工作室 machines and may test-fit; Kuzmin assembles**, in another building. Part sheets never ask the shop to assemble, fit hardware, set clearances or endplay. Assembly steps go on the assembly sheet (No. 03), marked `Kuzmin:`, and the shop's machining steps there are marked `工作室:`.
- **Show a section, not hidden holes.** Where holes, threads or pockets run inside a part, cut a section through them instead of drawing dashed hidden lines. Only a truly complex part may fall back to dashed lines, and even then look for a better view first. A full section at mid-thickness can replace the main view, as on the clamp halves (No. 17, 18).
- Section views are labelled `A-A ( 2 : 1 )` above the view, or just below it when dimensions fill the space above. The cutting line carries only the letter.
- A part made as one model but assembled from pieces is an assembly: give each piece its own part file and its own sheet, one part per page.
- Clock features that have no angular datum, such as a shaft flat, so they read square on the main view: edge-on at the top, or face-on. Set the clocking in the model; a view rotated about a shaft axis drags its section lines and breaks with it.
- Balloon leaders start at the circle edge, never cross each other and never pass through another balloon. Order balloons along a row or column in the same order as their targets.
- Split a hole callout when the holes serve different purposes, and say the purpose: `12 × Ø5.5 THRU, CSK … TO AL PROFILES` and `8 × … BACKING PLATES`.
- The hardware list is the complete buy list: every screw, washer and nut the model uses, with size, length and head type. Mounting holes that depend on another part's spacing, such as carriage feet on two rails, get slots for adjustment, with washers under the heads.
- Every bore, revolved feature, hole pattern and symmetric outline gets a centerline or center mark in plan and in section. The centerline states symmetry; a note does not.
- Dimension geometry on the views. Diameters go on the section; threads are leader notes such as `M3x0.5 - 6H`; chamfers and radii are leader notes such as `C0.5` and `R2`. Give a tolerance only where fit matters and write the limits: `Ø18 h10 (18.00/17.93)`, `Ø45.15 - 45.30`.
- Sheet text is limited to material, thickness, quantity and the occasional office note, in Japanese where it addresses the office. Anything geometric is a dimension.
- The accepted sets carry no revision letters or review status. Long parts and long plates use a break view, keeping both ends at a readable scale. A pattern shows one real pitch and then the full row, e.g. `25`, `60`, `17×60(=1020)`.

### Shop drawing workflow through COM

The bellows pass worked in this order. Each step names the recipe below it.

1. Check that Inventor has PIHTI.ipj active and record the open documents. Open the IDW invisibly; everything it loads is then task-owned. Work each sheet in its own transaction.
2. Fix the template before annotating: cutting-line letters, native view labels, and the part name in the title block ([labels and title block](#labels-and-title-block)).
3. Add centerlines automatically, then symmetry axes after a mirror test ([centerlines](#centerlines)).
4. Replace prose with dimensions and hole notes measured from the geometry. Compare each new value with the prose before deleting it ([dimensions and notes](#dimensions-and-notes)).
5. Break long parts and plates. Rescale to standard scales ([long parts and plates](#long-parts-and-plates)).
6. Build the overview sheet: thin isometric edges, balloons and a parts table ([overview sheet](#overview-sheet)).
7. Run the overlap check and fix what it reports. Save, export a review PDF to scratch, and render every sheet at A4. Repeat until clean ([layout check and verification](#layout-check-and-verification)).
8. Save, re-save if the export dirtied the drawing, and release the documents. Reopen the drawing invisibly to verify it. Export the shop PDF and thin it ([PDF export and publishing](#pdf-export-and-publishing)).

The COM helpers from that pass lived in the session scratch folder and are not committed. The recipes below are what they did.

### Assembly positions for drawings

1. Record the active positional representation, occurrence transforms and the operating constraints. Use a transaction for trial moves. Verify solved positions numerically, then restore the primary pose and constraint limits.
2. In the bellows stage, changing the offset override of a limit-enabled flush constraint left the carriage at its previous position. Two additional flush constraints using the same work-plane proxies fixed the required drawing poses. They are suppressed in Primary. Each drawing representation suppresses the operating travel constraints, enables the fixed-position constraints and supplies their offsets. Test both stage transforms and return to Primary before saving.
3. Pass the representation name as `PositionalRepresentation` in the `AddBaseView` options map. Check each view's `ActivePositionalRepresentation`. Use equal scales and align a fixed model point with `ModelToSheetSpace` when showing two poses. Set an explicit camera up vector and verify the bed is below the clamps in the finished view. Use the model's actual up axis. A transient camera accepted `Eye`, `Target` and `UpVector`; setting the arbitrary orientation enum on the camera failed. Pass the camera to `AddBaseView` with the arbitrary orientation enum instead.
4. Move whole sheets with `d.BrowserPanes.Item("Model").Reorder(targetNode, before, movedNode)`, using `GetBrowserNodeFromObject(sheet)`. It also works on an invisibly opened drawing. Check both `DrawingDocument.Sheets` and the exported PDF. Refer to drawings by their stable IDs so page reordering does not invalidate the shop notes.

### Section views

- Activate the sheet before enumerating annotations. Inventor returned empty collections for some unloaded sheets until activation.
- Place a section sketch on its parent view. Project the measured model point with `ModelToSheetSpace`, then use `SheetToSketchSpace` for the sketch line endpoints. Ground the line and generate the native section. For a short axial detail, the cutting-line length controls the length of the resulting section. Break automatic alignment with `Aligned = False` before positioning a section independently.
- Inspect the actual chord in a section through a shaft flat. If the flat has no specified clocking datum, rotate the displayed section so the flat reads horizontally. Preserve the cut plane and part orientation.
- To move or trim a cutting line, edit `SectionLineSketch`: delete its `GroundConstraint`, call `MoveTo` on the endpoints, add `AddGround` and call `ExitEdit`. Rescaling a parent view scales its cutting lines too, so retrim them afterwards. For an axial section, move only the free end so the section content stays the same.
- Cutting-line letters stay where Inventor puts them: about 1.03 cm to the side of the line and 0.49 cm in from its end. Setting `TextPosition` snaps back. To clear a letter, trim or shift the line, or move the dimensions around it. A cut through a flat may move anywhere along the flat.

### Labels and title block

- The JIS template prints cutting-line letters through `DrawingViewAnnotation.FormattedText`. Its default `<DrawingViewName/> / <DrawingViewSheetName/><DrawingViewSheetIndex/>.<DrawingViewSheetZone/>` renders `A / .` when the section is on its parent's sheet. Set `FormattedText` and `SecondFormattedText` to `<StyleOverride FontSize='0,45'><DrawingViewName/></StyleOverride>`. The decimal comma follows this machine's locale.
- Show native view labels with `ShowLabel = True` and `<StyleOverride FontSize='0,5'><DrawingViewName/>-<DrawingViewName/> ( <DrawingViewScale/> )</StyleOverride>`. Do not type loose label notes. `<DrawingViewScale/>` prints `1,35 : 1` for non-standard scales, so use standard scales. Place a label by testing candidate positions against dimension text and lines, notes, other views and the title block. Prefer above the view; below is acceptable when dimension lines block the space above.
- `<DerivedProperty DerivedID='29708'>` is the sheet name and `29707` the sheet scale. Edit the title block with `TitleBlockDefinition.Edit` (a by-reference sketch output, as in the geometry proxy recipe), replace the text box's `FormattedText` and call `ExitEdit(True)`. Name each sheet `nn Part name`, where `nn` is its page number. Read the result back from a freshly fetched text box.
- Replacing a note's `FormattedText` with plain text drops its `StyleOverride` font size. Carry the override over.

### Centerlines

- `DrawingView.GetAutomatedCenterlineSettings` takes one by-reference output. Set `ApplyToHoles`, `ApplyToCylinders`, `ApplyToRevolutions`, `ProjectionNormalAxis` and `ProjectionParallelAxis`, then pass the object to `SetAutomatedCenterlineSettings`. It returns the created marks and lines. Group center marks by position and delete duplicates of existing marks.
- Add a symmetry axis only after the projected geometry is shown to mirror across it. `DrawingCurves()` also returns stretches of the cutting line outside the part, so clip the start, end and center points to the view box first. Then use `Centerlines.AddBisector` on the two outline edges.
- In a section, `Sheet.Centerlines.AddBisector` with intents on the two parallel bore edges draws the bore axis. A diameter leader and a centerline are separate annotations.

### Dimensions and notes

- Pick curves by model size (`ModelGeometry.Geometry.Radius`) or by projected length divided by the view scale. Use `GeneralDimensions.AddLinear` with center intents (`kCenterPointIntent` = 57860), `AddDiameter` and `AddRadius`. For a diameter measured between section lines, set the text to `Ø<DimensionValue/>`.
- `Text.Origin` is not the centre of the text. Set it, read `Text.RangeBox` and shift by the difference. Text sits about 0.24 cm above its dimension line. Stack levels 0.8 cm apart; text with parentheses is taller. Where the model carries 144.98 for a nominal 145, set `Precision = 0`.
- To add a second arrow to a leader note, use `Leader.RootNode.AddLeader` with an object collection holding the new intent; `Leader.AddLeader` failed. Moving a leader note's `Position` bends the leader, and Inventor then rotated multi-line text vertically. Recreate the note with `LeaderNotes.Add([Point2d text, intent], text)` instead. The text lands on the far side of that point from the arrow. Use `<Br/>` to keep long notes inside the border.
- Round a derived value on the drawing with the dimension's `Precision`, for example 196.18 → `196.2`. Do not retype the text.
- The text of a new leader note sits on the side opposite the leader's first segment. A leader that runs right puts the text to the left of the anchor, and can push it off the sheet. A `StyleOverride` with only `FontSize` switched a leader note to Arial; add `Font='Tahoma'`.
- A diameter dimension draws the full diameter line through the centre. Place its text so that line misses notes inside the bore. For half of a split bore, give `R` plus a dimension from the parting face to the arc's `CENTER` intent.
- Dimension slots between matching ends, using the `CENTER` intents of the same-side arcs. Add a centerline along each slot with `Centerlines.Add(collection of both arc centres)`. Call it out as `8 × SLOT 5.5 × 8.5 THRU`.
- Use `HoleThreadNotes.Add` when a native Hole and Thread Note is needed. Its default note showed inches on the metric drawing. Pass the JIS metric dimension style, set `UsePartUnits = False` and inspect the note.

### Long parts and plates

- Set the view to a standard scale and call `BreakOperations.Add(84225, start, end, 84481, 3, gap_cm, 1, False)`, with start and end in sheet coordinates. Then retrim the cutting lines.
- In a broken view the outline edges come back as single curves spanning the break. A dimension between two such edges was created and then dropped, so anchor it to their end points (`kStartPointIntent`/`kEndPointIntent`). Map hole positions separately on each side of the break.
- The bellows lead screw went to 1:1 with a break from 110 to 930 mm. The table plate went to 1:2.5 with a break from 170 to 1000 mm, and its thickness moved to the header.

### Overview sheet

- At 1:5–1:20, the 0.5 mm `Visible (ISO)` edges black out shaded assembly views. Copy that layer to `Visible Thin (ISO)` at 0.018 cm and assign it to every `DrawingCurve.Segments(k).Layer` in those views only. About 14,500 segments took 110 s. A model change brings back default-layer edges, so run the pass again after one.
- `curve.ModelGeometry.ContainingOccurrence.Definition.Document.FullFileName` names the part behind each view curve. Attach each balloon to that part's curve nearest the balloon.
- The Monotaro assemblies have the structured BOM view switched off. Native balloons or parts lists would switch it on and dirty the owner's assemblies. Use the drawing-only `BP balloon` sketched symbol: a circle of radius 0.45 cm with eight rim `ConnectionPoint`s, an `InsertionPoint` at the centre and prompted text. Place it with `SketchedSymbols.AddWithLeader([Point2d balloon, GeometryIntent(curve, kMidPointIntent)], 0, 1, prompts)`, where `prompts` is a typed `SAFEARRAY(BSTR)`; a Python list fails. Give the leader a small dot (`ArrowheadType = 71949`). Balloon each part on the view of the subassembly that holds it in the model. A part hidden inside another gets a stacked partner placed with `SketchedSymbols.Add` touching it: 11, the nut, sits beside 14 on the bed view because the model fits it on the lead screw in the bed module, not in the rear carriage.
- A sketched-symbol leader always starts at the symbol's insertion point, and moving the leader's first node moves the symbol. To start the leader at the circle edge, use 16 copies of `BP balloon` (`BP balloon rim 00` … `15`), each with its `InsertionPoint` moved to the rim at k × 22.5°. Insert at `centre + 0.45 × (cos, sin)` of the direction to the target. Make these with `CopyTo` and `SketchPoint.MoveTo`: a definition built new through `SketchedSymbolDefinitions.Add`, even an exact rebuild of `BP balloon`, refused every leader. Rebuild intents from the old leader's `AttachedEntity.Geometry` before deleting it; the old intent dies with it. Check for crossing leaders and leaders through other balloons with segment tests before rendering.
- Take the per-subassembly counts from the top assembly: group `AllLeafOccurrences` by `OccurrencePath`. A nested subassembly, such as the rear carriage inside the bed module, gets its own list; the parent's list notes `(with rear carriage)` because its view shows it fitted. Assert that the lists sum to the table totals. Keep the lists clear of the shaded geometry; the overlap check does not see view curves.
- `CustomTables.Add` needs typed `SAFEARRAY`s (`VT_ARRAY|VT_BSTR` for titles and contents, `VT_ARRAY|VT_R8` for widths and heights). Inherited 4.5 mm text makes rows wrap, so assign the 3 mm `Table Text Small (JIS)` style. Row gap is set only on the style, so use `Table Compact (JIS)`. Applying a style resets the table title; set `Title` afterwards. Recreate the table rather than adding columns. With 3 mm text these widths hold every row on one line: No. 0.75, Part 4.2, Qty 0.8, Material 2.55, Stock 1.6. Narrower Material or Stock columns wrapped rows to double height. A renumber can rewrite cells in place through `Rows.Item(r).Item(c).Value`, and balloons through `SetPromptResultText(textBox, value)`.

### New part sheets

- `Sheets.Add(9997, 10242, name)` ignores names with a comma and leaves `:n`; sheet names cannot contain commas. Add `AddDefaultBorder()` (`AddBorder` with the `Default Border` definition fails) and `AddTitleBlock(JIS)`.
- For a section as the main view, place the seat or face view first, sketch a horizontal line through its middle on that view, ground it, and call `AddSectionView(parent, sketch, position, 32258, scale, True, "A")`. Delete the old main view; projected children survive. Name the section `A` and set its annotation text to `<DrawingViewName/>` only, or the cutting letters print the template's `name / .` reference.
- In a section, holes split the outline edges where they cross them. Look for the longest collinear piece of an edge, not the whole edge, and take overall widths from end-point intents.
- `DrawingView.Camera` can be edited and applied on an existing view, but the view's section lines, break and dimensions move with it and re-attach to the wrong edges. Undo with `TransactionManager.UndoTransaction`, which steps back through the following `Set Active Sheet` and publish transactions first. Clock the feature in the model instead.

### Layout check and verification

- Overlap check: collect every dimension's `Text.RangeBox`, `DimensionLine` and extension lines, every note box and leader segment, view labels, and the approximate cutting-letter boxes. Report text overlapping text, and text crossed by another object's line. It found what renders alone missed. It does not cover sketched symbols or tables, so check those in the render.
- Render every sheet at A4 after each layout pass. Before reporting, reopen the saved drawing invisibly with `SilentOperation` on. Check `ReferenceMissing`, every dimension's and centerline's `Attached`, and the dirty state, then close it. Do not assume an empty session: record the documents already loaded and close only those the check opened. If the drawing opens dirty, its referenced assemblies are stale or a table recalculated. Update and save the stale parents or the drawing, then check again until it opens clean.

### PDF export and publishing

- **Save the native drawing before starting the PDF translator.** End the editing transaction and write the changed IDW with `Save2(False)`. Confirm the drawing is clean. In the bellows review, the translator produced a complete PDF but held an internal transaction long enough to block the native save. With a custom table on a sheet, the export left the drawing dirty; save once more afterwards and confirm it is clean before releasing.
- Export all sheets with the PDF translator: `All_Color_AS_Black = 0` for color views, `Remove_Line_Weights = 0` to keep distinct weights, `Vector_Resolution = 400`. Set `SilentOperation = True` around `SaveCopyAs` and never export inside an open transaction. A test export inside a transaction left a modal "Publish Inventor File to DWF" prompt that blocked the COM caller until its Accept button was pressed.
- Tahoma has no Japanese glyphs. In the export, notes and table cells fell back to Malgun Gothic, a Korean font whose shapes for `工作室` match Japanese. For longer Japanese text in a note, set a Japanese font with `<StyleOverride Font='Yu Gothic UI'>…</StyleOverride>`; that rendered correctly in a test export. A font override inside a table cell was not tried.
- Thin the line weights with `pihti-dedup pdf-strokes <export.pdf> <shop.pdf> --pages <page range>`. It applies the [tested width mapping](log/2026-11-16-bellows-centerlines-and-pdf-weights.md). The [bellows publishing recipe](../bellows-probe/monotaro-assembly-order.md#drawing-publication) uses all 23 pages and explicitly allows separate shaded-view image objects. The tool refuses inline images, unknown widths and incremental PDFs. Compare the extracted text with the raw export.
- Check for pre-existing and newly opened documents before and after exports. Release task-owned invisible handles and close clean, unreferenced parents first. Closing a parent can release dependencies and invalidate their COM handles, so re-enumerate before acting on the next set. Leave visible, pre-existing or dirty owner documents open.
