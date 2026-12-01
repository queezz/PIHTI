# ESP32 current logger

The Rev A display and three-button board fits on a replacement front face inside a 113.29 mm version of the TC logger sleeve.

## Current head as another sandwich layer

Open [TC-current-layer-fit.iam](TC-current-layer-fit.iam) for the current layered
variant. It keeps the successful display assembly and original electronics,
then adds [TC-current-head-layer.iam](TC-current-head-layer.iam) inside the
sandwich. The head sits below the red shelf in the supplied orientation, with
the sensor facing the new outside wall. Its loop connects to one XT60E-F on
the additional rear-panel area. Wires are intentionally omitted.

![Current-head layer, rendered from the saved STEP without live desktop access](current-layer-head.png)

The sleeve's nominal stack width increases from 60 to 100 mm. Its 113.29 mm
length and other cross-section dimension remain. The display and rear panels
extend only onto the added-layer side, preserving the existing control and
USB/SD positions. The new front wing has the same flat retaining-lip bearing
plane and rounded corners as the original face. This is a wider whole-box
variant of the existing sandwich, rather than the superseded front bay below.

The 3 mm mounting plate uses the corner tie rods and four 4 mm bosses on the
head's actual 57 x 39 mm mounting pattern. The Ø2.5 mm blind pilots accept four
M3 x 6 screws directly in plastic. A second instance of the existing outer
frame encloses the layer; the previous frame remains its inner support. Four
100 mm rods replace the 60 mm rods. New plain Ø7 x Ø3.2 mm spacers are 2 and
32 mm long. Existing frames, electronics, nuts and hardware files are reused.

The current-head STEP shells are now stitched into a solid PCB/component body,
including the actual sensor aperture; the source part is updated in place.
The PCB underside is 4 mm above the added plate. Pin tails clear that plate by
2.095 mm; the sensor clears the outer frame by 5.505 mm. The XT60E-F uses its
real 25 mm flange-hole pitch, two M3 x 10 screws and M3 nuts. There are no case
holes for a conductor through the sensor and no change to the original TC logger.

Native checks found 215 leaf occurrences and no missing references or unhealthy
features. Independent BRep checks tested 810 candidate solid pairs; only expected
threaded engagements remain. Doctor has no affected blockers and all affected
STEP mirrors are current. Measurements and ownership evidence are recorded in
`current-layer-build.json`, `current-layer-check.json` and
`current-layer-ownership-check.json`. The new additions are grounded for fit
review; the inherited assembly relationships remain healthy. Physical fit,
printed pilots and the actual wire loop still need a dry assembly.

## Rev A display panel for the original sandwich

Open [TC-logger-display-panel-fit.iam](TC-logger-display-panel-fit.iam) under `PIHTI.ipj` to see the new front PCB, OLED and three keys installed in the TC logger. The face uses the original four panel fixings. The one-piece sleeve and its red retaining lip surround the controls.

The top assembly contains the sleeve, [display module](TC-logger-display-module.iam), [sandwich](TC-logger-sandwich.iam) and [rear panel module](TC-logger-rear-module.iam). The sandwich uses four instances of a [tie rod with its two nuts](TC-logger-M3-tie-rod.iam). Open the display module to edit the PCB mounting, screw seats and individual key travel limits.

The [Rev A board](LK-front-panel-revA.ipt) contains 19 solids imported directly from the [original KiCad STEP](front-panel-revA.step). The OLED occurrence uses the existing [0.96-inch module](../esp32-ambient-logger/STEPs/OLED-128x64-0.96.ipt) in its `no-connector` model state. The [OLED mount](TC-logger-OLED-mount.iam) carries the straight four-pin DS1 header and four bolted standoffs on the 21 × 23 mm hole pattern. Each standoff is a flat-ended Ø4.60 mm cylinder with a straight Ø1.90 mm bore. The header sets the laminate separation at 2.54 mm. The two lower OLED pads project 0.02 mm, so the standoff part has model states for the two measured lengths.

![Section through the upper OLED standoffs and the four DS1 pins](TC-logger-OLED-mount-section.png)

The M1.6 × 8 socket screws have Ø3 mm heads to clear the OLED glass. The nuts fit behind the carrier. The DS1 model uses the KiCad 9 library's `PinHeader_1x04_P2.54mm_Vertical.step` with both ends trimmed to their installed lengths. Header geometry © 2017 KiCad StepUp, CC BY-SA 4.0 with the KiCad design exception. [Screw dimensions](https://www.accu.co.uk/metric-cap-head-screws/3784-SSCF-M1-6-8-A2) · [KiCad library license](https://github.com/KiCad/kicad-packages3D/blob/master/LICENSE.md)

![Inventor Home view with the display upright, lettering on top and logo at right](TC-logger-display-panel.png)

The [sleeve](LK-TC-logger-display-sleeve.ipt) extends 3.29 mm at the front. The original red ring sits in the groove and bears on the flat front face around its entire perimeter. The nominal bearing band is 1.60 mm wide and covers 404.28 mm². The nearest button edge is 5.60 mm inboard of the ring in plan. The rear panel and sandwich retain their original mounting positions.

![Section through the flat bearing band and nearest button](TC-logger-retainer-section.png)

The [print kit and assembly notes](../../3D-printing/TC-logger-display-panel/) cover this front-panel revision. The current-head sandwich layer is described above. It uses one Amass XT60E-F panel socket; the former machined front-bay study is superseded.

## Superseded enclosure study of 26 November

The dimensions, machining and wiring notes below describe the earlier extended-bay study.

One upright logger houses the Rev A Hall current head in an internal aluminium compartment and carries the Rev A OLED and three-button board on its removable front face.

![Assembled logger and open current-head compartment](current-logger-fit.png)

Open `ESP32-current-logger.iam` under `PIHTI.ipj`. This variant reuses the removable-panel TC logger chassis, Rev 1 breakout, ESP32, RTC, SD reader and rear access panel. The sleeve is in its installed position. The new front section is 88 mm wide by 80 mm high. The assembled depth including the button caps is 180.8 mm. The removable face sits 72 mm forward of the old front-face datum. Component placements are grounded for inspection.

## Parts and assembly

- Print one current bay, one panel receiver ring, one OLED/button face and three finger caps. The [print files](../../3D-printing/esp32-current-logger/) are in millimetres.
- Machine the shield tray from 6061 aluminium and cut the 1.5 mm aluminium lid. Tray dimensions are 76 × 58 × 34 mm. Tap the modeled Ø2.5 mm cores M3 × 0.5 for the PCB, rear fixings and lid. Keep the lid contacts and bonding point conductive.
- Mount the 64 × 46 mm head on its four pedestals with four M3 × 6 button heads. Seat the two conductor grommets in the tray side walls. The reference envelopes assume a Ø10 mm seat, 2 mm groove, Ø14 mm flange and Ø6.6 mm clear bore. Match the selected grommets and the actual insulated wire before machining. The Ø16 mm openings in the printed shell clear the grommets.
- The separate Ø9 mm lower shield opening takes an insulated bushing for the low-voltage harness. Route J1 to H-SPI and J2 as needed. Feed the wires before fitting connector housings that exceed the bushing bore. Dress the mated J3 calibration leads toward the PCB's top edge.
- With the front receiver ring removed, slide the tray into the bay from the front. Four M3 × 8 button heads secure it from the rear through recessed seats. Attach the M3 bonding stud through the tray's top wall and tighten its inner nut on bare metal. The outer nut pair clamps a 1 mm ring terminal above the printed shell. Connect it to the instrument earth and verify continuity of the tray and lid on the assembled hardware. Secure the lid with four M3 × 6 button heads.
- Attach the bay at the logger's existing four front-panel screws. Fit the receiver ring with four M3 × 20 button heads. Mount the 47 × 54 mm front PCB face-on with four rear-entry M2 × 4 screws, route its I²C cable above the shield, and close the face with four M3 × 8 side screws. The sleeve, PCB sandwich and rear USB/SD access retain the modular logger's interfaces.

## Display and controls

The 0.96-inch OLED uses the archive's corrected module outline with the pins on top and a 2.5 mm solder-header spacing. The original 30 mm square window centres it 5.89 mm above the panel centre. Three 6.8 mm square openings clear the tactile switches, two Ø2.8 mm windows expose the LEDs, and a 2.05 mm pocket clears the J2 pin tails in the supplied STEP. Clip J1 tails for the display stack as specified by the board designer.

Each Ø12 mm cap has a split plunger socket, a lead-in and four pockets for the switch-cover rivets. Nominal cap-to-cap clearance is 4 mm and rest clearance over the face is 0.6 mm. Test one cap against the physical switch before printing the others. The press fit and full switch stroke depend on the printed socket and installed switch.

## Fit evidence and limits

| Check | Measured in CAD |
| --- | ---: |
| Lid to nominal HO 6-P body | 3.005 mm |
| Lid to mated J3 plug envelope | 14.105 mm |
| Front PCB to receiver ring | 0.405 mm |
| Front PCB assembly to shield lid | 13.82 mm |
| Each of two Ø3 mm insulated passes to the Hall aperture | 0.90 mm minimum |
| Seated sleeve end to bay shoulder | 1.20 mm |

The HO 6-P manufacturer drawing gives an 8 × 8 mm aperture with its lower edge 7.35 mm above the seating plane. Its centre is therefore 11.35 mm above that plane. The native head reference uses a conservative 20.9 mm high housing envelope and this aperture in place of KiCad's short solid HO8 proxy. The secondary connector check uses JST's 9.8 mm mated height. [LEM drawing, page 14](https://www.lem.com/sites/default/files/products_datasheets/ho-p-series-v4.pdf#page=14) · [JST XH assembly layout](https://www.jst-mfg.com/product/pdf/eng/eXH.pdf)

An independent solid check found a clear front insertion path with the receiver ring, earth stud and primary conductor removed. It also checked the printed face against the front PCB, the seated sleeve against the bay, and both straight conductor passes through the shell, grommets and aperture. The external return loop, its bend radius, cable strain relief and voltage suitability depend on the selected cable. The actual OLED, J3 plug, grommets and earth continuity still need a physical fit check before energized use. This assembly uses the existing Rev 1 logger breakout. A Rev 1.5 substitution needs its own tall-component fit check.
