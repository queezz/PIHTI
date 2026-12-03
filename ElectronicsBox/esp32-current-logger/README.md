# ESP32 current logger

The selected Hall current logger is the 65 mm inward-sensor design, with the owner's original OLED insert front and one rear XT60 current input (owner, 2026-12-03).

## Selected 65 mm Hall current logger

Open [Hall-current-simple-oled.iam](Hall-current-simple-oled.iam) for the
selected complete box with the owner's original printed OLED insert. The
owner chose the **65 mm** inward design on 2026-12-01 and this front on
2026-12-03 while waiting for the front PCB. The Hall sensor faces into the
middle section. `Hall-current-inward-trial.iam` remains a native PCB-front
alternative, not the current print selection.
Open [Hall-inward-sandwich.iam](Hall-inward-sandwich.iam) to inspect the inner
assembly. The Hall mounting plate itself closes that end of the sandwich;
the additional outer frame and four outer posts are unnecessary. Its separate
printed shelf retains the original tapered mounting roots. The RTC is turned
180 degrees in its PCB plane and shifted 13 mm across the shelf, with its
mounting holes moved together. This clears the six-way J1 LOGGER connector's
mating plug and an initial 4 mm wire exit. J2 AUX and J3 CAL are optional; J1 is
the normal operating connection. The original outward assembly is preserved.

The unused MAX sensor bosses are removed from this Hall-only shelf. A separate
[SD module](Hall-SD-XH-module.iam) replaces the old right-angle pins with a
six-way XH header soldered directly to the board. Clip its solder tails to
about 1 mm beyond the PCB underside. The XH's 2.50 mm pitch differs from the
SD board's 2.54 mm pads: the centered row needs about 0.10 mm adjustment at
each end. Check that soldered fit before assembly. The shared SD model and
card-slot position are unchanged.

The [print kit](../../stl/hall-current-logger-65mm/README.md) contains the
complete 65 mm printed set, quantities and bed orientations.

## Current front and rear panels

Use only [stl/hall-current-logger-65mm](../../stl/hall-current-logger-65mm/README.md)
for the selected prints. The superseded panel-revision and oled-fronts print
folders were removed at the owner's request. The separate breakout prototype
is a different object. The already printed sleeve and sandwich remain unchanged.

The selected [original-insert front](LK-Hall-original-insert-front-panel.ipt)
restores the exact aperture, shoulder pockets and friction seat around the
owner's unchanged `oled-screen-mount.ipt` and screen surround. The OLED uses
its original four M2 × 4 screws and full-length pins. The insert/surround retain
their exact relative pose from `SensorBox-panel-fit.iam`; the front panel has
zero native solid difference from the original-insert revision in `0616daa`.
There is no carrier PCB, socket extension, added bezel or button set in this
selected build. The newer designs remain native alternatives for inspection.

The rear retains the shaped XT60 seat and original corner returns. Two
**open-top hex nut seats** project 3.2 mm inside, with 6.0 mm across-flats pockets
for standard 5.5 mm M3 nuts. Drop the nuts in from inside. The roofs and side
loading slots are removed: there are no floating ring bridges. The two
**M3 × 8 countersunk screws** use the exact connector-relative positions from
`TempController-v2.iam`, replacing the longer button screws. No inserts are used.

The donor's two stepped bridge features are now copied too. The earlier flat
flange-recess closure omitted them and failed in the owner's physical print.
The corrected 0.6/0.3 mm stages preserve connector and screw positions. See the
[CAD and FDM guide](../../docs/contributor/cad-fdm.md) for the source and digital
checks. The owner deferred the actual Orca/physical trial for later. Test prints
are final validation outside agentic design; later results are additional data.

![Open-top XT60 nut seats](review-views/hall-open-top-xt60-rear.png)

Native evidence: `hall-selected-simple-fit-check.json`,
`hall-open-top-nut-seats-check.json` and `hall-selected-rear-full-check.json`.
Checks cover the full box, unchanged owner interfaces, screw engagement,
nut drop-in path and the rear against both full assemblies. Actual printed
fit and wire bends remain physical checks. Earlier fit records describe their
historical revisions; removed print variants remain available in Git history.
The [saved CAD scripts](../../scripts/inventor/hall_logger/README.md) preserve
the build and verification procedures for later inspection.

![Inward Hall sandwich, rendered offline from its saved STEP](hall-inward-sandwich.png)

The inward PCB has a nominal 3 mm stand-off, with 1.095 mm pin-tail clearance
to the plate. Its blind M3 pilots leave a 1 mm closed floor and 0.545 mm
screw-tip clearance. The display group is centered on the narrower front. Separate
front/rear panels retain four panel fixings each, and the rear XT60 uses the
same tested TempController mounting geometry. The sleeve, rods and panels
belong to the selected design. The 95 mm outward variant is retained separately.
Both Hall sleeves are engraved `Hall Logger`.
The [complete inward box view](hall-inward-box.png) shows the centered controls.

Full assembly with the sleeve pulled rearward for visibility:
[front and internals](review-views/hall-65-sleeve-back-front.png),
[opposite side](review-views/hall-65-sleeve-back-opposite.png), and
[elevated side](review-views/hall-65-sleeve-back-top.png).
The boards, both panels and their hardware retain their assembled positions.

## Open prototyping holder

[Hall-breakout-prototype.iam](Hall-breakout-prototype.iam) mounts the original
Rev 1 breakout and Rev A Hall board side by side on one open plate, with the
existing socketed ESP32. The 95 × 130 mm holder has a 3 mm base and eight 6 mm
standoffs with 45-degree tapered roots. Both measured hole patterns are retained;
eight M3 × 8 screws fasten directly into blind plastic pilots. USB, XH connectors,
jumper rows and the current aperture remain accessible.

![Assembled open prototype holder](prototype-holder-assembly.png)

The [print kit](../../stl/hall-breakout-prototype/README.md) contains one oriented
STL and hardware/fit notes. The [editable holder](LK-Hall-breakout-prototype-holder.ipt)
has fully constrained, consumed sketches. Native fit and mesh evidence is in
`prototype-holder-check.json` and the kit manifest. The new print needs a physical
dry fit; shared board and enclosure sources are preserved.

## 95 mm outward alternative

The **95 mm outward version** remains available for comparison. It is not the
selected Hall logger design.

Open [Hall-current-logger.iam](Hall-current-logger.iam) for the complete box,
or [Hall-current-sandwich.iam](Hall-current-sandwich.iam) for the complete inner
stack. The current head sits below the original red shelf in the supplied
orientation, with the sensor facing outward and an internal loop to one rear
XT60E-F. Wires are omitted. The original RTC, SD reader, ESP32 and display parts
remain shared.

![Complete Hall sandwich, rendered offline from its saved STEP](hall-current-sandwich.png)

The sleeve's nominal stack width is 95 mm. Its 113.29 mm
length and other cross-section dimension remain. The display, carrier and keys
are centered together on the widened front. Its native outline and bearing land
are continuous; the added blank wing is gone. USB/SD access remains in its tested
position. The rear has the XT60 and USB/SD openings only; the weather-sensor hole
is removed. Each panel has six internal screw stations, including the new layer.

The new 3 mm red plate is a structural sandwich member. The redundant inner
frame and four tiny shims are removed. A 29 mm variant of the existing green
panel post meets it directly and preserves the original panel screw stations.
Four 27 mm rounded rectangular posts support the added layer and its additional
panel fixings. Existing outer frames, four 95 mm tie rods, nuts and screws
complete the full stack.

The plate follows the print-tested red shelf: rounded outline, edge breaks and
45-degree tapered boss roots. Its 57 x 39 mm PCB mounting pattern has straight
Ø2.5 mm blind plastic pilots for M3 x 6 screws. Bosses seat on the actual bottom
copper at 3.965 mm above the plate; the nominal laminate underside is 4 mm above
it. A rounded front-edge relief clears the centered carrier connector. Pin tails
clear the flat plate by 2.095 mm; the sensor clears the outer frame by 0.505 mm.

The XT60 cut is the actual finished negative from the owner's
`TempController-v2/tc-back-panel-150W.ipt`, including its polarized corner radii
and screw seats. Two M3 x 10 screws and M3 nuts retain the connector on its
25 mm flange pitch. There are no conductor holes through the case.

The PCB is a native multibody import of [current-head-revA.step](current-head-revA.step),
exported directly from `code/labkeeper-boards` with KiCad colors, solder mask,
silkscreen and copper. Only the documented short Hall proxy is replaced by the
existing corrected housing/aperture; the PCB is not fused into one grey body.
Source hashes, export options and library-reader messages are in
`current-head-import-check.json`.

Feet follow the outer edges through `feet_side_edge_inset` and the depth-driven
foot span. A temporary +10 mm width/depth change preserved their measured edge
offsets; the final dimensions were restored. Evidence is in `current-layer-feet-check.json`.

Native reference, relationship and solid-fit evidence is in
`current-layer-check.json`, `hall-inward-fit-check.json`, `current-layer-structural-check.json`,
`current-layer-xt60-check.json` and `hall-current-native-rename-check.json`.
The original downloaded SD PCB has a 0.01147 mm nominal edge overlap with its
print-tested post; the new post reproduces exactly the same contact, documented
in `hall-current-legacy-sd-fit.json`. The original fit and USB/SD positions are
preserved. Physical assembly, printed pilots and the actual wire loop still need
a dry fit of the selected design.

The original inward-trial contact evidence remains in
`hall-inward-shelf-contact-check.json`. The final connector revision is checked
in `hall-wired-layout-check.json`: the RTC's small inherited reference contact
is unchanged; the SD pin/PCB overlap is the intended solder interface. The
new header clears the printed shelf. Both mated connector envelopes clear the
RTC and other neighboring parts. Selection does not constitute a physical
print test; electrical interference and the complete cable loop are not simulated.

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
