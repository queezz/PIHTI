# Rev A display panel for the TC logger

| Print | Quantity | Orientation |
| --- | ---: | --- |
| [Front face](LK-TC-logger-display-face.stl) | 1 | Flat exterior on the bed |
| [Key](LK-TC-logger-display-key.stl) | 3 | Finger face on the bed |
| [Longer sleeve with both grips](LK-TC-logger-display-sleeve.stl) | 1 | Rear end on the bed |
| [Original red ring](LK-TC-logger-display-retainer.stl) | 1 if needed | Bearing side on the bed |

The STLs use millimetres and include their bed orientations. Reuse the existing red ring if available. Keep the sleeve and its two grip meshes together when assigning fuzzy skin. The 113.29 mm sleeve places the front groove 3.29 mm farther forward. The exterior of the face is flat from the integral OLED window to the ring seat.

The face sliced in 72 layers with supports disabled at a 0.20 mm layer height and 0.4 mm nozzle. The four rear mounting ears have horizontal screw bores. Automatic support targets the ears in the test profile. Check the bridges at the bore crowns in the first print.

1. Mount the OLED on the 47 × 54 mm front PCB with its header at the top. The fit assembly assumes the corrected 0.96-inch module, a 2.5 mm header spacing and clipped J1 tails. The J2 tails have a dedicated pocket.
2. Seat the PCB against the rear face. Secure it from the PCB side with four M2 × 4 screws in the printed pilots. Align the two LEDs with their sight holes and the active glass with the 23.4 × 13.1 mm window.
3. Seat the three keys on the switch plungers from the front. Refit the panel with the four original side screws and slide the sleeve over the sandwich. Snap the red ring into its groove against the flat face. Check key return, window alignment and free sleeve movement on the printed parts.

Each 12 mm key has 0.45 mm radial clearance through its 0.4 mm of modeled travel. At rest its top is 0.25 mm above the face and 4.49 mm behind the sleeve nose. Actual switch travel, socket grip and printed sleeve clearance need a physical fit check.

In the assembled CAD model the front PCB clears the four nearest sandwich mounts by 0.405 mm and the logger side plates by 0.50 mm. The OLED clears the face by 0.43 mm. Check the face perimeter for first-layer flare before seating the sleeve.

[Inventor fit assembly](../../ElectronicsBox/esp32-current-logger/TC-logger-display-panel-fit.iam) · [Assembly Home view](../../ElectronicsBox/esp32-current-logger/TC-logger-display-panel.png)
