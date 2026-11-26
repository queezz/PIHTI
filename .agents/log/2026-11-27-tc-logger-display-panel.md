# Fit the Rev A controls inside the TC logger sleeve

The owner asked to make the display panel first after reviewing the stepped enclosure study. The new fit assembly derives from the modular sensor-box sandwich and places the original one-piece sleeve at its installed datum.

## CAD and print files

`ElectronicsBox/esp32-current-logger/` contains the new display face, key, fit IAM and assembled preview. The face keeps the donor panel’s shoulder, original mounting ears and four side fixings. Its inset mask frames the OLED glass and leaves openings for the two LEDs and three recessed keys. Four rear-entry M2 × 4 screws secure the PCB. The native source parts for the existing logger retain their original files. `3D-printing/TC-logger-display-panel/` contains the two print meshes and fit notes. The former extended-bay package is marked as a superseded study.

## Verification

- Reopened the saved IAM under PIHTI.ipj and checked 51 placed components and 143 referenced documents. Native feature and reference checks passed. The private Inventor session released its task-owned documents.
- Independent solid checks found zero overlap between panel and sleeve, OLED, PCB or keys. Key radial gap is 0.45 mm at rest, and the face clears each key by 0.32 mm after 0.4 mm of travel. The keys are 1.2 mm behind the sleeve nose. The closest face-to-sleeve shoulder gap is 0.059 mm, also measured on the original face.
- The STEP assembly places the PCB 0.405 mm from the nearest sandwich mounts, 0.50 mm from the two side plates and 4.30 mm from the Rev 1 breakout. Both face-down STLs are single connected watertight volumes. Physical fit, switch feel and solder-header height await hardware.
- Reviewed both current-logger IAMs in the refreshed Doctor inventory. No reference findings or ambiguous filenames affect this folder. All three new STEP mirrors are current. The workspace has three older stale mirrors and one missing mirror under bellows and boron probe folders.
- 545 tests passed. Ruff passed and the strict MkDocs build completed. The notes checker retains its two existing missing-summary findings in BoronProbe_2026 and Plasma Vessel_2026.

## Next fabrication step

Fit a printed face and one key to the actual front PCB and sleeve. The follow-on integrated current-head layer uses flat grounded aluminium plates, the original sandwich construction, a uniform sleeve, and one Amass XT60E-F socket with the measured path between its pins.
