# Hall logger connector clearance and print kit

Prepared the selected 65 mm inward Hall logger for printing, incorporating the
owner's SD-header, unused MAX-mount and RTC/XH clearance corrections.

## Decisions and native changes

- Kept the owner's tested shelf, rounded rectangular posts, tapered mounting
  roots and fixed panel/SD-slot interfaces. No extra padding or case growth.
- Turned the RTC 180 degrees about its PCB normal and shifted it 13 mm in
  negative world Y. Its final datum is [7, -8.804040901, -17.791544682] mm.
  Moved existing Sketch6 with the RTC, retaining Extrusion6/Chamfer9 roots;
  three healthy origin-plane relationships constrain the revised occurrence.
- Removed the unused MAX pattern's Extrusion9, Chamfer10 and Extrusion8 from
  `LK-Hall-inward-shelf.ipt`. The original shared shelf is unchanged.
- Made `Hall-SD-XH-module.iam` from the original SD assembly, replacing its six
  old right-angle pins with a direct top-entry XH six-way. The archived header
  is preserved; `Hall-SD-XH-header-short-tails.ipt` models tails clipped to
  1 mm beyond the 1.25 mm board. Retained the PCB/card-holder transforms.
- Saved only the revised shelf, sandwich and new SD files. J1 LOGGER is the
  required normal operating head connector; AUX and CAL remain optional.

## Delivered

`stl/hall-current-logger-65mm/` has 13 binary STL files, 26 printed pieces per
box, a quantity/orientation README, print preview and hashed export manifest.
The explicit `stl` destination follows the owner's request. A profile-free sleeve
3MF additionally preserves three named closed parts for the grip/fuzzy-skin
workflow. Print it instead of the sleeve STL, not in addition.

Updated the selected build record, design notes and colored saved-STEP views,
including all three sleeve-pulled-back angles. Earlier full-trial fit reports
remain historical; `hall-wired-layout-check.json` is the final changed-part and
mated-connector evidence. `hall-print-native-check.json` records native health,
saved-source hashes, mirror exports and Doctor findings.

## Verification

- Native part features, nested relationships and loaded references are healthy.
  Forty-three changed-solid candidate pairs were checked. The 0.091099 mm³ RTC
  reference contact is inherited from the tested shelf; 0.024141 mm³ at the SD
  pins/PCB is the solder interface. No new printed-part collision remains.
- Both mated XH envelopes, including an initial 4 mm wire exit, clear all
  neighboring physical solids. The existing J1 header's occupancy of its own
  envelope is explicitly distinguished from an obstruction. In the installed
  sleeve pose, RTC bodies clear the case by at least 7.908 mm; J1/SD reserved
  envelopes clear it by 10.695/16.914 mm.
- Exported saved native inspection copies to STEP, without saving loaded owner
  originals. Open Cascade tessellation uses 0.025 mm absolute/5 degree angular
  deflection. Independently reloaded every mesh; bounds differ by less than
  0.00054 mm and volumes by less than 0.04% from native measurements. Winding,
  positive volume and bed contact pass. All ordinary meshes and each sleeve/
  grip constituent are closed. Touching sleeve solids are deliberately retained;
  a global welded mesh is nonmanifold at their shared faces. The companion 3MF
  independently reloads as three closed parts of one build object.
- Re-extracted both OLED spacer model states from the current full-assembly
  STEP before final tessellation. Inspected the print-orientation sheet and all
  three revised colored review views, including curves, ears and tapered roots.
- Doctor/STEP refresh: 1133 natives, 1125 current, seven unrelated stale, one
  unrelated missing, zero blockers. Exact baseline paths are in the native
  check JSON; no dummy replacements or hidden findings.
- `git diff --check` and strict MkDocs build pass. Notes check reports only its
  two existing missing-summary findings in BoronProbe_2026 and Plasma Vessel_2026.

## Ownership and limitations

No live desktop/browser access. Scratch and trial exports stayed outside
Dropbox. The temporary native STL-copy attempt failed with a COM RPC error;
final meshes use the verified saved STEP fallback. No speculative Inventor
restart or process termination was used. Two exact task-owned read-only geometry
workers were stopped after command-line/PID verification; owner processes were
preserved. Export inspection copies were released and closed parents first.
The two newly created SD documents remain loaded as dependencies of protected
owner parents. Their loaded design signatures match their saved native copies;
task-open references were released and closure requested. Automatic update flags
remain with that parent dependency closure. No inspection copy remains loaded;
see `hall-print-ownership-check.json`. The owner parents were not force-closed.

The owner's original three ambient logger edits, shared OLED spacer/mount edits,
November notes and bellows DXFs are excluded from this task's staging. The owner
also saved the top Hall assembly and front panel during work; those inputs are
preserved and excluded from this commit. Their exact working hashes are recorded
in the print manifest, so the kit identifies its saved source revision even while
those owner changes remain uncommitted. No task save was issued for either file.

The XH header is 2.50 mm pitch versus 2.54 mm SD pads; center the row and check
the roughly 0.10 mm end-lead difference physically. Clip solder tails after
soldering. Dry-fit the actual crimp housings, complete cable bends, Hall current
loop, pilots and new prints. Electrical coupling is not simulated.
