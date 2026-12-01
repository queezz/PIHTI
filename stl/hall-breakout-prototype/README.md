# Breakout and Hall prototype holder

A single open plate for the original Rev 1 ESP32 breakout and Rev A Hall sensor
board, arranged end to end like the supplied prototype photo.

Print **one** [holder STL](hall-breakout-prototype-holder.stl), in millimetres.
It is already oriented with the flat underside on the bed and the eight
standoffs upward. Add **eight M3 × 8 button head screws** directly into the
printed Ø2.5 mm pilots.

![Holder in its print orientation](holder-print-orientation.png)

| Feature | Size |
| --- | ---: |
| Plate footprint | 95 × 130 mm |
| Flat plate thickness | 3 mm |
| Standoff above plate | 6 mm |
| Overall printed height | 9 mm |
| Boss / root diameter | 6 / 12 mm |
| Root slope | 45 degrees |
| Breakout mounting pattern, holder X × Y | 77 × 53 mm |
| Hall mounting pattern, holder X × Y | 57 × 39 mm |
| Board edge gap | approximately 13 mm |
| Closed pilot floor | 1 mm |

The corners are R5 with 0.4 mm perimeter edge breaks. The tapered roots follow
the owner's print-tested shelf pattern. No enclosure, unused mounting stations
or extra spacers are required. USB, XH plugs, jumper rows and the Hall aperture
remain accessible.

Open [PIHTI.ipj](../../PIHTI.ipj), then the
[assembled prototype](../../ElectronicsBox/esp32-current-logger/Hall-breakout-prototype.iam)
or [editable holder](../../ElectronicsBox/esp32-current-logger/LK-Hall-breakout-prototype-holder.ipt).
The assembly includes the existing colored board models, socketed ESP32 and
all eight screws. The original source models are unchanged. The populated Hall
model also fits the bare Rev A PCB shown in the photo.

All four holder sketches are fully constrained, consumed and hidden. Native
checks verify mounting axes, board/holder/hardware clearance and the blind-pilot
floor. The only solid overlaps are the intended screw engagement in plastic.
The lowest electronic pin clears the flat plate by 2 mm, and M3 × 8 screw tips
remain 1.58 mm above the pilot floor. Dry-fit the actual boards and printed
pilots before final tightening; this new holder has not yet been print-tested.

[Export manifest](export-manifest.json): native and STEP hashes, print transform
and independent mesh checks. Tessellation comes from the saved solid STEP at
0.025 mm absolute / 5 degree angular deflection. The mesh is closed, consistently
wound and positive-volume; dimensions are 95 × 130 × 9 mm. Use your established
material and fit settings, with the supplied orientation.
