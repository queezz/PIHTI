# Hall OLED fronts and compact XT60 nut traps

Print one of these front options for the selected 65 mm Hall current logger.
The sleeve, retainer and sandwich remain unchanged. The common rear panel now
uses compact M3 nut traps. This kit supersedes the fronts and long insert-post
rear in the earlier panel-revision kit.

![Supplied print orientations](print-orientations.png)

| File | Quantity | Option | XYZ size, mm |
| --- | ---: | --- | --- |
| [hall-oled-fronts-simple-panel.stl](hall-oled-fronts-simple-panel.stl) | 1 | Simple OLED, available now | 73.4 × 64.4 × 14.35 |
| [hall-oled-fronts-pcb-panel.stl](hall-oled-fronts-pcb-panel.stl) | 1 | Front PCB with female socket | 73.4 × 64.4 × 14.35 |
| [hall-oled-fronts-bezel.stl](hall-oled-fronts-bezel.stl) | 1 | Front PCB with female socket | 36.60 × 45.60 × 8.79 |
| [hall-oled-fronts-upper-spacer.stl](hall-oled-fronts-upper-spacer.stl) | 2 | Front PCB, upper OLED holes | 4.6 × 4.6 × 11.04 |
| [hall-oled-fronts-lower-spacer.stl](hall-oled-fronts-lower-spacer.stl) | 2 | Front PCB, lower OLED holes | 4.6 × 4.6 × 11.02 |
| [hall-oled-fronts-key.stl](hall-oled-fronts-key.stl) | 3 | Front PCB, taller captive caps | 14.6 × 14.6 × 14.14 |
| [hall-oled-fronts-rear-nut-traps.stl](hall-oled-fronts-rear-nut-traps.stl) | 1 | Both options | 74 × 65 × 19 |

Coordinates are millimetres, centered in XY with the bed at Z = 0. Panels and
the separate bezel have their exterior faces down. Spacers have a flat end down;
keys have the retaining flange down. Check the panels' horizontal fixing holes
and short key-pocket overhangs in the slicer with your usual material/settings.
The bezel prints as a separate shallow shell so the main panel can remain flat.

## XT60: short nut holders, no inserts

Replace the earlier insert-post rear STL in the slicer with
[hall-oled-fronts-rear-nut-traps.stl](hall-oled-fronts-rear-nut-traps.stl).
The XT60 holders project only **4 mm inside** the panel, instead of 16 mm.
The four existing panel returns keep their original dimensions.

Slide two ordinary **M3 nuts** into the side-loading hex pockets, then start
both **M3 × 10 button-head screws** from the XT60's outside flange. The hex walls
stop the nuts turning; a rear roof retains them axially. Start both screws before
closing the box. The pockets accept the repo's 5.5 mm-across-flats, 2.4 mm-thick
nuts, with 0.15 mm clearance at each flat and 0.2 mm axial clearance. No heat-set
inserts or M3 × 20 screws are used.

The shaped XT60 flange recess and body opening remain. The inner sides of the
holders are deliberately relieved beside the connector, avoiding a thin printed
wall. Native checks show 0.5 mm nut-to-connector clearance and a clear sliding
insertion path. Check the short roof bridges in the slicer and dry-fit the nuts.

## Simple OLED: four integral mounting posts

Open [Hall-current-simple-oled.iam](../../ElectronicsBox/esp32-current-logger/Hall-current-simple-oled.iam).
The screen now fastens directly to the panel. Four short supported posts and
blind M2 pilots are part of the panel, on the proven **21 × 23 mm** OLED pattern.
No separate friction-fit holder or screen surround is required.

![Four integral supports, viewed from inside](../../ElectronicsBox/esp32-current-logger/review-views/hall-simple-four-posts-inside.png)

Fit the OLED from inside, glass toward the centered window, and use **four
M2 × 3 socket-head screws** through the board into the printed pilots. The
remaining four outer panel fixings use the existing M3 × 8 screws. The two
mounting lands next to the proud copper pads are relieved by the measured
0.01 mm; the board sits on its four lands without touching the glass or flex.

Clip the four long exposed male pins by about **1.4 mm**, leaving approximately
4.47 mm beyond their insulator. The untrimmed vendor pins touch the existing
shelf; this trim clears it without modifying the sandwich. Check your wire plugs
and wire bends during the dry fit. The simple option has no front carrier PCB
or carrier-mounted female socket.

Use the specified M2 × 3 screws. Longer screws can damage the front. The nominal
plastic engagement is about 1.98 mm, tip clearance 0.32 mm and closed pilot floor
0.51 mm. Printed pilots and actual screws still need a gentle physical dry fit.

The [exploded inside view](../../ElectronicsBox/esp32-current-logger/review-views/hall-simple-four-posts-exploded.png)
lifts the OLED and its four screws away from the mounting posts for clarity.

## Front PCB: both headers and a screwed-on bezel

Open [Hall-current-inward-trial.iam](../../ElectronicsBox/esp32-current-logger/Hall-current-inward-trial.iam).
The complete modeled stack contains a **standard 8.5 mm female socket** on the
carrier, a **2.54 mm male-strip insulator** on the OLED, four supports and the
fasteners. The laminate spacing is **11.04 mm**, with 11.02 mm lower supports
where the copper pads project. The male mating pins retain their full 6 mm
engagement; only their OLED solder tails are trimmed to the installed length.

The new bezel encloses the taller OLED and attaches through the original four
carrier mounting stations. Its flat rear seats on the unchanged front-panel
bearing plane. The main panel clears the complete OLED board and socket.

Hardware for the front PCB option:

- One standard 1×4, 2.54 mm-pitch female socket, 8.5 mm body height.
- The OLED's standard male strip, with full mating pins.
- Four **M1.6 × 16** socket screws and the four existing M1.6 nuts for the
  OLED/support/carrier stack; the old M1.6 × 8 screws are too short.
- Four **M2 × 12** screws through the carrier and panel into the bezel's blind
  printed pilots; these replace the earlier M2 × 4 board screws.
- Four existing M3 × 8 panel screws.

Assemble and check the socketed OLED/support stack first. Insert the three caps
from inside the main panel. Place the bezel from outside, align the carrier from
inside, then fit the four M2 × 12 screws. They engage about 4.06 mm of printed
pilot. The bezel roof clears the glass by 0.475 mm and the nearest screw head by
at least 0.375 mm. The button flanges remain captive behind their shoulders;
their original switch positions and travel are unchanged. The taller cap faces
stand **0.8 mm above the bezel** so fingers can reach them normally.

Use this panel, bezel and spacer set together. The earlier short spacers and
flat PCB-front window do not fit the female-socket stack. Use the new taller
caps; the earlier short captive caps remain available for the older flat front.

## Evidence and sources

All seven meshes reload closed, consistently wound and at the bed plane. Their
volumes agree with the saved native solids within 0.04%.
[export-manifest.json](export-manifest.json) records quantities, native/STEP/STL
hashes, transforms, dimensions, volumes and bed contact. Tessellation is
0.025 mm absolute deflection and 5 degrees; the native part numbers identify
the actual spacer and screw lengths.

The [native fit record](../../ElectronicsBox/esp32-current-logger/hall-oled-fronts-fit-check.json)
covers both complete boxes, cap travel, contacts and current STEP mirrors.
Nominal threaded fits, solder joints, mating socket contacts and the small
standard-screw underhead fillet contact at the PCB drill edges are recorded
separately from unexpected collisions. Check the actual hardware and flexible
wiring before final assembly; the revised fronts have not been print-tested.

The header and socket STEP files are unchanged KiCad 9 library geometry;
the male solder-tail trim is a native downstream feature. Attribution and
source hashes are in `hall-oled-connector-provenance.json` beside the native
assembly. KiCad library geometry uses
[CC BY-SA 4.0 with the KiCad design exception](https://github.com/KiCad/kicad-packages3D/blob/master/LICENSE.md).

Keep the remaining [65 mm kit](../hall-current-logger-65mm/README.md) parts.
