# h-BN target mount (e)

Removable holder for a 30 × 18 × 5 h-BN slab in the ICF70 diagnostic cross. It enters through the west port on a KF40 blank and sets the slab face at 15° to the beam.

## Read first

**FAILURE — the east strap-screw heads clip the end of the scan.** At the head rows (z ±5.5) the beam is clean only to u 6.2 (domed ISO 7380 head) or u 5.05 (the pihti-cad `M3x6-BHCS` head). The scan runs to u 6.5. At z = 0 the beam is clean to u 6.55. The drawings still show strap t1.5. Kuzmin decides the fix; the recommended one is strap t1.0, clean to u 8.05 / 6.9 at the head rows.

**Pending — bore.** The narrowest real opening (reducer, gasket, cross arm) is not measured. The mount needs r 15.75 about the port axis, which leaves 2.25 per side in the Ø36 CAD cross bore.

| Check | View | Datum | Result |
| --- | --- | --- | --- |
| Strap t1.5 or t1.0 | sheet 01 section A-A, sheet 05 | strap face on the block shoulder | |
| Narrowest bore, reducer → gasket → cross arm | sheet 01 section A-A | port axis | Ø |
| Received M3 button screw head: dk, k | — | head seat | dk  / k |

Still open, kept as drawn: pocket depth 2.5; stud M4 × 30 (or × 35); slab 30 × 18.

## Files

| File | Content |
| --- | --- |
| `hbn-mount.iam` | 01 target mount assembly: blank, pipe, stud and two thin nuts, angle block, retainer, two straps, slab and six button screws |
| `hbn-mount-kf40-blank.ipt` | 02 bought ISO-KF NW40 blank with the Ø6 locating pocket, derived from `ContentCenter/NW/NW40-blank.ipt` |
| `hbn-mount-pipe.ipt` | 03 pipe Ø6 × 1.5, 64.3 long, tacked into the pocket |
| `hbn-mount-angle-block.ipt` | 04 wire-cut A6061-T6 angle block, 18 thick |
| `hbn-mount-strap.ipt` | 05 strap, SUS304 t1.5, two off |
| `hbn-mount-retainer.ipt` | 06 retainer under the slab, SUS304 t1.5 |
| `hbn-slab-30x18x5.ipt` | the slab, cut from an As One BN-□30-5 plate |
| `hbn-mount-icf70-station.iam` | fit check: cross, ICF70–KF40 adapter, centring ring, clamp, mount, PALP probe and an assumed membrane clamp flange |
| `hbn-mount-checks.json` | interference, clearance and beam results of the fit check |
| `HBN-mount-A4-JIS.idw` | shop drawing, sheets 01–06; PDF in `Drawings-PDFs/HBN-mount-A4-JIS.pdf` |
| `HBN-mount-04-angle-block-profile.dxf`, `HBN-mount-05-strap.dxf`, `HBN-mount-06-retainer.dxf` | wire-cut profiles written from the native part faces; layers `VISIBLE` and `HOLES` |

Bought hardware comes from `ContentCenter/Fastners/` (`M4x30-threaded-stud.ipt`, `M4-thin-nut.ipt`, `M3x6-BHCS.ipt`) and `ContentCenter/NW/` (blank, ring, clamp).

## Pose

- Station frame: origin at the cross centre, +x east to the beam window, +y north to the PALP probe, +z up.
- The mount frame starts at the blank's sealing face and is parallel to the station frame. The sealing face is 109.32 west of the cross centre: cross 60.3, adapter 45.21, ring 3.81.
- T, the slab face centre, is 102.85 from the sealing face, at station (−6.47, 2.4, 0). The beam line runs at y 2.4, z 0. T is 25 from the membrane along the face normal; the membrane plane is y 26.55.
- Depth is set to 73.8 ±0.4 from the sealing face to the block's back face. Roll is set by eye through the window at installation.

## Status

Draft for review. The handoff with the open items, fit checks and beam check is in `.agents/log/2026-12-10-hbn-target-mount-inventor.md`.
