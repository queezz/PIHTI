# h-BN target mount (e)

Removable holder for a 30 × 17.5 × 5 h-BN slab in the ICF70 diagnostic cross. It enters through one side port of the cross on a KF40 blank, with the beam window on the opposite side port, and sets the slab face at 15° to the beam. In the room the probe comes from East and the in-line far port faces West. The thesis assemblies put the mount on the North side port and the beam window on the South; the students may swap the two.

## Read first

**Resolved — the beam now clears the scan end.** Strap 05 and retainer 06 are t1.0 (were t1.5; decided 10 December from the beam table). With the strap resting on the slab corner and the block shoulder, the beam is clean to u 8.05 (domed ISO 7380 head) or u 6.9 (the pihti-cad `M3x6-BHCS` head) at the head rows z ±5.5, and to u 8.4 at z = 0. The scan needs u 6.5. At t1.5 these were 6.2 / 5.05 and 6.55.

**Two retainers (owner, 10 December).** Retainer 06 is now two off, the same part on the block's bottom and top faces, caging the slab in z. The slab is cut to 30 × 17.5 ±0.1 × 5 and stands on the bottom retainer with 0.5 nominal play under the top one (0.2–0.8 with the block at 18 ±0.2). The straps hold the face, so the play does not move T. The block's retainer holes are threaded M3 × 6 from both faces of the Ø2.5 through drill.

**Pending — bore.** The narrowest real opening (reducer, gasket, cross arm) is not measured. The mount needs r 15.38 about the port axis, set by the beam-side retainer-screw heads (top and bottom alike). That leaves 2.62 per side in the Ø36 CAD cross bore and 4.12 in the Ø39 adapter bore.

| Check | View | Datum | Result |
| --- | --- | --- | --- |
| Narrowest bore, reducer → gasket → cross arm | sheet 01 section A-A | port axis | Ø |
| Received M3 button screw head: dk, k | — | head seat | dk  / k |

Still open, kept as drawn: pocket depth 2.5; stud M4 × 30 (or × 35).

## Files

| File | Content |
| --- | --- |
| `hbn-mount.iam` | 01 target mount assembly: blank, pipe, stud and two thin nuts, angle block, two retainers, two straps, slab and eight button screws |
| `hbn-mount-kf40-blank.ipt` | 02 bought ISO-KF NW40 blank with the Ø6 locating pocket, derived from `ContentCenter/NW/NW40-blank.ipt` |
| `hbn-mount-pipe.ipt` | 03 SUS pipe Ø6 × 1.5, 64.3 long, three TIG tacks in the pocket |
| `hbn-mount-angle-block.ipt` | 04 SUS angle block, 18 thick, outline from DXF 04 |
| `hbn-mount-strap.ipt` | 05 strap, SUS t1.0, two off |
| `hbn-mount-retainer.ipt` | 06 retainer, SUS t1.0, two off: one on each block face, above and below the slab |
| `hbn-slab-30x17.5x5.ipt` | the slab, 30 × 17.5 × 5, cut from an As One BN-□30-5 plate |
| `hbn-mount-icf70-station.iam` | fit check: cross, ICF70–KF40 adapter, centring ring, clamp, mount, PALP probe and an assumed membrane clamp flange |
| `hbn-mount-checks.json` | interference, clearance and beam results of the fit check |
| `HBN-mount-A4-JIS.idw` | shop drawing, sheets 01–06; PDF in `Drawings-PDFs/HBN-mount-A4-JIS.pdf` |
| `HBN-mount-04-angle-block-profile.dxf`, `HBN-mount-05-strap.dxf`, `HBN-mount-06-retainer.dxf` | outline profiles written from the native part faces; layers `VISIBLE` and `HOLES` |

Bought hardware comes from `ContentCenter/Fastners/` (`M4x30-threaded-stud.ipt`, `M4-thin-nut.ipt`, `M3x6-BHCS.ipt`) and `ContentCenter/NW/` (blank, ring, clamp).

## Pose

- Station frame: origin at the cross centre, +x toward the beam window, +y toward the PALP probe (East in the room), +z up. These axes replace the earlier compass names ("east" beam, "north" probe, "west" mount), which were turned 90° from the room.
- The mount frame starts at the blank's sealing face and is parallel to the station frame. The sealing face is 109.32 from the cross centre on the mount side: cross 60.3, adapter 45.21, ring 3.81.
- T, the slab face centre, is 102.85 from the sealing face, at station (−6.47, 2.4, 0). The beam line runs at y 2.4, z 0. T is 25 from the membrane along the face normal; the membrane plane is y 26.55.
- Depth is set to 73.8 ±0.4 from the sealing face to the block's back face. Roll is set by eye through the window at installation.

## Status

Draft for review. The handoff with the open items, fit checks and beam check is in `.agents/log/2026-12-10-hbn-target-mount-inventor.md`.
