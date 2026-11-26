# Rev A display panel for the TC logger

Print one [face](LK-TC-logger-display-face.stl) and three [keys](LK-TC-logger-display-key.stl). Both STL files use millimetres and lie face-down on the bed. The internal OLED ledge and back of each key socket are small bridged areas. Check the first key on a physical switch before printing the other two.

1. Mount the OLED on the 47 × 54 mm front PCB with its header at the top. The fit assembly assumes the corrected 0.96-inch module, a 2.5 mm header spacing and clipped J1 tails. The J2 tails have a dedicated pocket.
2. Seat the PCB against the rear face. Secure it from the PCB side with four M2 × 4 screws in the printed pilots. Align the two LEDs with their sight holes and the active glass with the 23.4 × 13.1 mm window.
3. Seat the three keys on the switch plungers from the front. Refit the panel with the four original side screws and slide the sleeve over the sandwich. Check key return, window alignment and free sleeve movement on the printed parts.

Each 12 mm key has 0.45 mm radial clearance in its well. At rest its top is 0.25 mm above the face and 1.2 mm behind the sleeve nose. After 0.4 mm of modeled travel, the key still clears the face by 0.32 mm. Actual switch travel, socket grip and printed sleeve clearance need a physical fit check.

In the assembled CAD model the front PCB clears the four nearest sandwich mounts by 0.405 mm and the logger side plates by 0.50 mm. The closest sleeve contact region is at the original panel shoulder, with 0.059 mm nominal clearance on both versions. Check that shoulder for first-layer flare or burrs on the print.

[Inventor fit assembly](../../ElectronicsBox/esp32-current-logger/TC-logger-display-panel-fit.iam) · [Assembled views](../../ElectronicsBox/esp32-current-logger/TC-logger-display-panel.png)
