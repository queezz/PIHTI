# Rev A display panel for the TC logger

| Print | Quantity | Orientation |
| --- | ---: | --- |
| [Front face](LK-TC-logger-display-face.stl) | 1 | Flat exterior on the bed |
| [Upper OLED standoff](LK-OLED-insulating-standoff.stl) | 2 | Either flat end on the bed |
| [Lower OLED standoff](LK-OLED-insulating-standoff-lower.stl) | 2 | Either flat end on the bed |
| [Key](LK-TC-logger-display-key.stl) | 3 | Finger face on the bed |
| [Longer sleeve with both grips](LK-TC-logger-display-sleeve.stl) | 1 | Rear end on the bed |
| [Original red ring](LK-TC-logger-display-retainer.stl) | 1 if needed | Bearing side on the bed |

The STLs use millimetres and include their bed orientations. Reuse the existing red ring if available. Keep the sleeve and its two grip meshes together when assigning fuzzy skin. The 113.29 mm sleeve places the front groove 3.29 mm farther forward. The exterior of the face is flat from the integral OLED window to the ring seat.

The face sliced in 72 layers with supports disabled at a 0.20 mm layer height and 0.4 mm nozzle. The four rear mounting ears have horizontal screw bores. Automatic support targets the ears in the test profile. Check the bridges at the bore crowns in the first print.

The standoffs are Ø4.60 mm outside with a Ø1.90 mm through-hole. The pair beside the header measures 2.54 mm long. The lower pair measures 2.52 mm to seat on the OLED's copper pads. Both meshes sliced in 14 layers with a 0.4 mm nozzle and 0.18 mm layer height. The test used a 0.20 mm first layer for the upper pair and 0.18 mm for the lower pair. Check the finished height against the physical header before soldering.

1. Pass four M1.6 × 8 socket screws through the OLED from the display side. Slip a standoff over each screw and fit DS1 through both boards, with its plastic body between them. Fit four M1.6 nuts behind the front PCB. Seat all four standoffs and the header before soldering. The modeled DS1 pin ends extend 0.63 mm beyond the OLED laminate and 1.00 mm beyond the carrier. The front-panel assembly assumes clipped J1 tails and includes a pocket for J2.
2. Seat the PCB against the rear face. Secure it from the PCB side with four M2 × 4 screws in the printed pilots. Align the two LEDs with their sight holes and the active glass with the 23.4 × 13.1 mm window.
3. Seat the three keys on the switch plungers from the front. Refit the panel with the four original side screws and slide the sleeve over the sandwich. Snap the red ring into its groove against the flat face. Check key return, window alignment and free sleeve movement on the printed parts.

Each 12 mm key has 0.45 mm radial clearance through its 0.4 mm of modeled travel. At rest its top is 0.25 mm above the face and 4.49 mm behind the sleeve nose. Actual switch travel, socket grip and printed sleeve clearance need a physical fit check.

In the assembled CAD model the front PCB clears the four nearest sandwich mounts by 0.405 mm and the logger side plates by 0.50 mm. The OLED clears the face by 0.495 mm. Check the face perimeter for first-layer flare before seating the sleeve.

[Inventor fit assembly](../../ElectronicsBox/esp32-current-logger/TC-logger-display-panel-fit.iam) · [Assembly Home view](../../ElectronicsBox/esp32-current-logger/TC-logger-display-panel.png)
