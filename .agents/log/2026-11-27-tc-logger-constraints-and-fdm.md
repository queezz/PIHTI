# Constrain the TC logger and revise the face for FDM

The owner identified two surface imports, a face-down support shelf, the rear-facing Home view and an all-grounded, flat assembly. This revision addresses the front-panel fit assembly. The historical extended-bay study also uses the corrected board and OLED references.

## Changes

- The logger directly uses the shared OLED in its no-connector state. Its suppressed connector leaves seven active solid bodies. The front PCB is a linked multibody Inventor import of the original KiCad STEP in the assembly folder. Its 19 solids and zero work surfaces survive reopen. The original and assembled PCB volumes both measure 5054.6814 mm³. Both old reference IPTs were retired after confirming zero native parents and matching their committed contents.
- The top IAM contains the original sleeve, sandwich, display and rear modules. The four sandwich tie rods share one master with both nuts. Fasteners live with their service modules. All new IAMs have one grounded datum, and the other occurrences have healthy native relationships. Constraint counts are 9 at the top, 70 in the sandwich, 23 in the display module, 8 in the rear module and 8 in the rod master. The three keys each have a 0.4 mm working range and a resting position.
- The picture-2 Home camera shows the upright controls, top lettering and right-hand logo. Verified by invoking Home from a different camera after reopening. The original assembly coordinate frame is retained.
- The printed face now uses one editable drafted perimeter and three circular through bores. The face-down STL is a single closed volume. PrusaSlicer produced 72 layers at 0.20 mm using a 0.4 mm nozzle with support disabled. A second test using 45° automatic support and solid rectilinear infill reduced total support and interface extrusion from 1105.67 to 145.16 mm of filament. The remaining external bridge at the rear ear bores has a roughly 5.1 mm toolpath including anchorage. Physical switch feel and an actual print remain outstanding.

## Verification and affected paths

The Inventor files and preview are in `ElectronicsBox/esp32-current-logger/`. The face STL and print notes are in `3D-printing/TC-logger-display-panel/`. The fabrication and assembly recipes are in `.agents/inventor-how-tos.md`.

- Composed the saved hierarchy and checked all 51 original placements. The largest origin shift was 0.0146 mm. Hex nut positions with different clocking were checked by solid overlap. The OLED and PCB cleared the face. Sleeve clearance is 0.60 mm, OLED clearance is 0.43 mm, and radial key clearance is 0.45 mm at rest and at the modeled pressed position.
- The catalog refresh reported no reference or filename findings in the six logger IAMs. The previous missing and stale probe or logger-family mirror findings were already present at intake. Private Inventor processes released all task-owned documents. The owner’s three edited ambient-logger source files were excluded from this change.
- The full test suite passed (545 tests). Ruff passed. The notes checker retains its existing two missing summary findings in the boron probe and plasma vessel folders.

The next mechanical stage remains the internal flat-aluminium current-head sandwich with one XT60E-F. This front-panel change does not qualify the current-head packaging or a physical print.
