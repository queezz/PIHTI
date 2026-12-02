# Hall current logger panel revision

This is a historical panel revision snapshot. **Use the
[current panel kit](../hall-current-logger-oled-fronts/README.md) instead.**
The simple front now has integral screw supports, the PCB front accounts for
the female socket, and the rear uses short 4 mm M3 nut holders instead of the
long insert posts. The instructions and files below describe the old snapshot;
its native assembly links now open the updated design.

Replacement panels for the selected **65 mm Hall logger**. Keep the sleeve,
retainer, sandwich, posts and rods already printed. Their interfaces and the
sleeve's native file are unchanged. Choose one front option below; both use the
same revised rear panel.

![Print orientations](print-orientations.png)

| Print file | Quantity | Use | Size XYZ, mm |
| --- | ---: | --- | --- |
| [hall-rear-xt60-inserts.stl](hall-rear-xt60-inserts.stl) | 1 | Both options | 74 × 65 × 19 |
| [hall-front-simple-oled.stl](hall-front-simple-oled.stl) | 1 | Original simple OLED mount | 73.4 × 64.4 × 14.35 |
| [original-oled-mount.stl](original-oled-mount.stl) | 1 | Simple OLED option; reuse an existing mount if available | 36 × 36 × 15.86 |
| [original-oled-sleeve.stl](original-oled-sleeve.stl) | 1 | Simple OLED option's existing screen surround | 31.6 × 32.2 × 16.33 |
| [hall-front-captive-keys.stl](hall-front-captive-keys.stl) | 1 | New front PCB option | 73.4 × 64.4 × 14.35 |
| [hall-captive-key.stl](hall-captive-key.stl) | 3 | New front PCB option | 14.6 × 14.6 × 5.35 |

Files are in millimetres, centered in XY, with the intended bed at Z = 0.
The panels have their exterior down and mounting ears upward. Check the rear
XT60's 1 mm recessed seat and the panels' horizontal fixing holes in the slicer;
use local support beneath the recess floor where the chosen process needs it.
Caps have their broad retaining flange down. Check the small socket bridge in
the cap and the original OLED mount's tilted face before printing.

## XT60 seat and inserts

The connector now sits in a **1 mm deep shaped flange recess**, with 0.15 mm
side clearance. Its original polarized body opening and 25 mm screw pitch remain.
Two supported rounded-square posts carry the inserts behind the connector body.
The rear panel's total 19 mm depth is unchanged.

Use **two repo M3 × 5 mm heat-set inserts**, maximum outside diameter 5 mm,
and **two M3 × 20 button-head screws**. The receiving pilots are Ø4.6 × 5.2 mm,
based on the repository's earlier insert trial. Heat the inserts into the
inside ends of the posts until flush; let them cool, then install the XT60 and
the screws from outside. No loose nuts are required. The modeled engagement is
3.9 mm, with 0.5 mm between the inserts and connector plastic. Check one pilot
with the actual insert and material before heating both. Do not substitute the
old M3 × 10 screws.

## Simple OLED front, available now

Open [Hall-current-simple-oled.iam](../../ElectronicsBox/esp32-current-logger/Hall-current-simple-oled.iam).
This complete assembly shares the selected sandwich, printed sleeve and revised
rear module. The new front uses the owner's existing `oled-screen-mount.ipt`,
OLED, four M2 × 4 screws and screen surround, preserving their relative poses.
The mount aperture is centered across the final panel. Its 36 mm flange and
32 mm intermediate shoulder have matching rear clearance pockets.

Fit the OLED to its original mount with four M2 × 4 screws. Install the existing
surround and mount from the panel's inside, using the original friction-seat
interface. Fit the panel with its four existing M3 × 8 panel screws. The front
carrier PCB, three keys and four small OLED standoffs from the PCB-front option
are omitted. This option provides the OLED; it does not add substitute buttons.

## New PCB front, with captive buttons

Open [Hall-current-inward-trial.iam](../../ElectronicsBox/esp32-current-logger/Hall-current-inward-trial.iam)
for the PCB-front option. Print its revised front and three new caps together.
The earlier front and unflanged caps are superseded by this pair.

Insert the caps from inside the panel, finger faces outward, then fit the PCB
with the original four M2 × 4 screws. Each Ø14.6 mm rear flange sits in a Ø15 mm
pocket behind the Ø12.9 mm panel guide. The shoulder prevents outward loss;
the installed PCB closes the inside. The hollow skirt clears the switch body.
Retention does not depend on the switch socket's friction. Caps stand 0.8 mm
proud at rest and have 0.2 mm outward float before meeting the shoulder.

Native checks cover rest, 0.25/0.4 mm inward travel, the outward stop, both full
enclosures and the new rear posts. The existing small switch-socket contact and
plastic screw engagement are retained; insert interference is intentional.
The new printed panels, pilots and caps still need a physical dry fit.

## Export evidence

[export-manifest.json](export-manifest.json) records source/STEP/STL hashes,
quantities, transforms, dimensions, volumes, bed contact and closed-mesh checks.
The four revised parts use Open Cascade STEP tessellation at 0.025 mm absolute
deflection and 5 degrees. The two unchanged OLED parts use Inventor's native STL
translator (`ExportUnits=5`, `Resolution=0`, `OutputFileType=0`) followed by the
listed rigid bed transform. This avoids a STEP tessellator failure on one valid
curved mount face. Both resulting meshes are closed and match native volume
within 0.01%; the native parts were not altered.

Design and native fit evidence: [panel revision notes](../../ElectronicsBox/esp32-current-logger/README.md#panel-revision-and-front-options).
Use the [original 65 mm kit](../hall-current-logger-65mm/README.md) for unchanged
parts; do not reprint the sleeve for this revision.
