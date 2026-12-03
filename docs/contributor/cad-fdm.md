# CAD and FDM design

Start with the owner's manually drawn, print-tested parts and preserve the
features that make them print and fit. Agentic design covers CAD and digital
verification. Physical test printing is the final validation stage; its results
can provide additional data for later revisions.

## Copy functional features, not only the outline

Read the feature tree and inspect sections before copying an interface. A
connector opening can include a flange recess, stepped bridge landings, screw
passages, nut seats, lead-ins and edge finishes. Copying its final outline alone
can lose the manufacturing design.

| Native reference | Design to study |
| --- | --- |
| `ElectronicsBox/TempController-v2/tc-back-panel-150W.ipt` | XT60 seat, short countersunk screws and two bridge stages |
| `ElectronicsBox/esp32-ambient-logger/oled-screen-mount.ipt` | Owner's original printed OLED insert and mounting pattern |
| `ElectronicsBox/modular-sensor-box/sensor-box-oled-sleeve-trial.ipt` | Mating surround, friction surfaces and finished edges |
| `ElectronicsBox/esp32-ambient-logger/temp-logger-shelf-v2.ipt` | Tapered PCB boss roots on a flat plate |
| `ElectronicsBox/modular-sensor-box/sensor-box-upper-mount-spacer.ipt` | Rounded rectangular posts with panel screw stations |

Measure the actual hardware and exact model state. Names such as “standard
socket” or a historical spacer filename do not establish an installed dimension.
Preserve interfaces to parts already printed unless a change is necessary and
explained.

## Design in the direction the layers are built

Choose the print orientation before designing a recessed seat or captive nut.
For the Hall rear, the exterior face lies on the bed. The broad XT60 flange
recess must close progressively as the layers rise.

A circular perimeter over an empty recess can start with nothing under it.
Reducing the final hole diameter does not give that first circular path an
anchor. A staged interface first bridges between existing walls, then gives the
following layer a landing for the final opening. Inspect the first extrusion at
each transition, including the ends where the bridge is supposed to land.

### Hall XT60: the omitted steps

The failed Hall rear copied the connector opening but omitted the owner's
`Extrusion19` and `Extrusion20`. These are **join features**, with 0.6 mm and
0.3 mm extents, that form the bridge stages. The earlier Boolean copy cropped
the donor at Z = 3 mm and excluded them below that plane.

![Failed flat seat after printing](../assets/fdm/hall-failed-flat-seat.jpg){ width="420" }

The repaired interface copies the actual donor solid through the complete
bridge region. Alignment uses the identical connector's installed coordinate
frame. The profiles are not scaled. The existing connector, M3 × 8 countersunk
screws, open-top nut seats and 3 mm Hall panel thickness stay in place. The
adapted transitions occur at print heights 1.0, 1.3 and 1.6 mm. These are measured
examples, not defaults for other parts.

![Sections through the copied bridge stages](../assets/fdm/bridge-layer-stages.png)

Fourteen section checks compare the exported Hall mesh with the transformed
donor. Maximum symmetric area difference is about 0.0011 mm² in the checked
interface. This establishes that the steps were copied.

An auxiliary headless PrusaSlicer comparison used 0.3 mm layers and a 0.6 mm
nozzle. At the first closure it found five nearly closed perimeter paths with
no previous-layer contact in the failed version and none in the corrected
version. The diagnostic allows a seam gap up to one nominal line width and
measures contact within half that width. It does not predict sag or anchor
strength.

![Old and corrected paths at the bridge stages](../assets/fdm/bridge-toolpath-comparison.png)

That auxiliary slicer still reports a floating-bridge-anchor warning. It is
recorded, not presented as a clean slicer pass. It is not the owner's complete
Orca printer/material profile. The corrected part has not had its physical
reprint trial yet.

## Agentic design and digital verification

**OrcaSlicer is the owner's normal slicer.** Use its actual printer, nozzle,
material and process profiles for the printing decision. An independent mesh
viewer or another slicer is an additional diagnostic.

1. Load the current STL in the intended orientation. Reload it when a file is
   replaced at the same path; a loaded object can retain the old mesh.
2. Slice in Orca and scrub through the transition layers. Check bridge strands,
   landing regions, hole perimeters, nut pockets and horizontal screw passages.
   Decide whether the profile needs a change before printing.
3. Correct the geometry or slice settings where the digital checks expose a
   problem. Verify native references, complete-assembly fit, mesh quality and
   manufacturing transitions at a level appropriate to the change.
4. Hand off the current CAD and print files with their verified state and
   remaining limitations. Agentic design does not require a physical test print
   before completion.

## Final physical validation

The owner or operator performs test printing after agentic design. A coupon or
complete part can validate the physical fit and printing assumptions. Photograph
or measure useful results and identify the affected feature or layer.

When supplied later, those results are **additional data points** for a subsequent
revision. They are not a required step inside the agent's design workflow. Do not
equate digital checks with a successful physical print. The owner deferred the
repaired Hall rear's actual Orca/physical trial for later on 2026-12-03.

## Fasteners and nut seats

Use the actual screw type and its datum. This Temperature Controller XT60 uses
M3 × 8 **countersunk** screws; their nominal length includes the head. An
under-head dimension from a button screw would change the engagement.

The current Hall rear has open-top 6.0 mm hex seats for modeled 5.5 mm M3 nuts:
0.25 mm clearance per flat, with 2.6 mm pocket depth for 2.4 mm nuts. The nut
drops in from inside and the walls stop rotation. The tightened screw provides
axial capture. There is no roof over the nut to bridge. These are dimensions to
test, not universal clearances for every printer or nut. Preserve a practical
loading direction and tool access.

## Preserve the rest of the enclosure

Use the proven rounded rectangular standoffs and panel screw stations. Study
the tapered boss roots and the owner's edge finishes. Center controls on the
final panel and keep feet at offsets from the outer edges. Review the complete
sandwich and both removable panels. Avoid blank padding or generic replacements
for tested interfaces without a reason.

## Save the evidence that helps the next iteration

Save the native files, current export, reference revision, orientation, hardware,
significant fit dimensions, useful slice settings and transition views. Add the
test-print result when available. Keep one unambiguous current print folder.
Preserve useful CAD automation source for inspection. Temporary models, G-code,
caches and trial renders stay outside Dropbox.

Selected Hall prints: `stl/hall-current-logger-65mm/`. Automation and inspection
notes: `scripts/inventor/hall_logger/`. Native automation and document-ownership
recipes: `.agents/inventor-how-tos.md`.
