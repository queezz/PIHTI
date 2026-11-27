# TC logger OLED standoffs and DS1 header

## Goal

Support the OLED at all four screw holes, model the soldered four-pin 2.54 mm header and retain the owner's flat-ended cylindrical spacer design.

## Changes

The new OLED mount IAM under `ElectronicsBox/esp32-current-logger/` contains the original corrected OLED, the installed KiCad pin strip, four insulating spacers, four M1.6 × 8 socket screws and four M1.6 nuts. The display module references that mount. The header's trimmed pins extend 0.63 mm beyond the OLED laminate and 1.00 mm beyond the carrier. Use the lower spacer state at the two bottom holes and the primary state at the top. Both are plain Ø4.60 × Ø1.90 mm tubes. Their nominal lengths are 2.52 and 2.54 mm to account for the lower copper pads in the saved model. The hardware selection and 2.54 mm insulator height are design assumptions for the physical build.

Updated the native fit assembly, design and print instructions, both standoff STLs and the CAD-derived section. The existing printed face and sleeve fit the new hardware.

## Verification

- Checked Doctor and the STEP mirror before editing and after the native saves. All seven logger assemblies resolved. The five stale mirrors and one missing assembly mirror elsewhere predated this edit. Native sessions closed with zero task-owned documents.
- The OLED mounting subassembly has 31 active constraints, the display module 23 and the top assembly nine. The header pins pass through the four matching holes on both boards. The OLED glass clears the face by 0.495 mm, the header by 1.365 mm and the nearest screw head by 0.385 mm.
- Intersected the mounting hardware with candidate solids throughout the saved top assembly. Four threaded engagements and four pin-to-solder joints account for the overlap. All four spacers have face contact at both ends, with the two lower ends bearing on the copper pads.
- Verified each STL as one watertight, positive-volume annulus. PrusaSlicer produced 14 layers without supports for each. The 0.18 mm layer height uses a 0.20 mm first layer on the upper pair and 0.18 mm on the lower pair. The notes check retains the two pre-existing missing introduction sentences in BoronProbe_2026 and Plasma Vessel_2026.

## Physical checks

Measure the actual DS1 plastic height and printed spacers and dry-fit both boards before soldering. The threaded fasteners are modeled using native cosmetic threads.
