# Thesis configurations

One named Inventor assembly per student thesis: the PIHTI line as that thesis uses it, composed from the installed assemblies so any session can open it, check it and cut figures from its STEP copy. Names follow `PIHTI-<Name>-<degree>-<year>.iam`, where the year is the winter of the configuration (theses defended February 2027 carry 2026).

| Assembly | Thesis | Status |
|---|---|---|
| `PIHTI-Suzuki-B4-2026.iam` | Suzuki, B4: PALP probe at the plasma box and at the ICF70 cross, h-BN target mount (e) | built 2026-12-10; positional representations PDP and PLD |
| `PIHTI-Kawabata-M2-2026.iam` | Kawabata, M2: PALP with the Ni screen-membrane head | built 2026-12-10; positional representation PDP |
| `PIHTI-Mizuno-M2-2026.iam` | Mizuno, M2: MonotaRO bellows stage with the 1300 mm pipe | requested 2026-12-10 |

The STEP mirror (the `pihti-cad-step` folder beside the workspace) holds `thesis-configurations/<name>.iam.step` for the saved state and, for assemblies with positional representations, one file per representation in `thesis-configurations/<name>.iam.step-positional/<rep>.step`. The exports leave out components hidden in the active design view; for the assemblies composed from the installed line, that is the "No-Cage" view, without the cathode cage, the short cage or `anode-on-flange`.

## PIHTI-Kawabata-M2-2026

The same line as Suzuki's below, with the same probe side, bypass tee, CF150 GV, reducer, 12.7 spacer and ICF70 cross. All the Pending points there apply here too. The differences:

- The PALP tip carries `Kawabata Probe Mods/screen-membrane/kawabata-screen-membrane.iam`. Its membrane, a Ni foil 21 mm across and 50 µm thick, modelled as Ø20 × 1.0, lies against the PALP tip-flange face. The screen carrier, ceramics and screws face the plasma.
- Membrane position = the foil's plasma-side face, 1.0 in front of the PALP tip-flange face. The positional representation PDP (= [Primary]) puts it at +23.31, so the PALP origin is at 157.31. The head front reaches x −4.36.
- No mount (e) and no viewport; all six cross ports except the vessel side are open.

Checks, in `PIHTI-Kawabata-M2-2026-checks.json`: 51 constraints, the stale `Hinge Angle` suppressed, all others healthy; no missing references. In PDP the head clears the plasma box by 2.92 and the hidden `anode-on-flange` by 3.91. The probe touches only the O-ring (seal squeeze) and the probe-window plates (PALP nipple and LP screens, as in Suzuki's PDP). The added parts touch nothing else. Fully inserted, the membrane would reach −300.54, 9.9 short of the cross centre (−310.44). The O-ring sits 342.71 from the pipe front at PDP.

Parts on the line: Suzuki's list below, without mount (e) and its west-port adapter, ring and clamp, without the viewport, and with `kawabata-screen-membrane` (1) instead of the assumed membrane clamp flange. CF70 gaskets: 7 (no cross–west adapter, no cross–viewport).

## PIHTI-Suzuki-B4-2026

**Pending — probe window plates.** In both representations the PALP probe passes through the solid `probe-window` bodies of both `plasma-box-probe-window-mesh-holder` parts (x 35–40 and 110–115). At PLD the Ø34 pipe takes 1005 mm³ out of each plate. The owner's Permeation model state of `Plasma Vessel/Plasma-vessel-with-plasma-box.iam` shows the same overlap with the PALP head, with the same volumes. Is there a mesh across the probe window, or does the plate stand in for an opening? Check against the plasma box itself.

**Pending — bypass tee position.** On the installed line the CF-70 bypass tee rides on the bellows stage, between the rear CF114–CF70 adapter and the O-ring gauge port. Here it sits straight on the GV70: GV70, tee, ICF70–KF40, NW40 joint, O-ring seal. Keeping the GV70's own ICF70–KF40 and adding a KF40–CF70 adapter in front of the tee would put PLD out of reach by 77.4 mm.

**Pending — far-side stack.** The ICF70 cross is Hayashi's six-way `mini-vessel.iam` from the git-ignored `staging/hayashi` folder, so this assembly opens only where Dropbox carries that folder. The 12.7 mm `cf70_hole_nipple` spacer between the reducer and the cross comes from Hayashi's build and is not confirmed on the line. Without it the cross centre moves to −297.74 and PLD to −271.19. The east viewport is an assumed envelope. CF gaskets are not modelled.

Composed from `bellows-probe/PIHT-Bellows-probe-monotaro.iam` as installed on 10 December 2026: the plasma vessel and its internals as they were, the MonotaRO bellows stage removed, and the second ICF152 cross replaced. The frame is the vessel's: origin at the plasma-vessel centre, +x toward the probe, +y up.

- Probe side, outward: `CF_152-70`, `CF70-nipple-65mm`, `Gatevalve_70_pneumatic`, `CF-70-Tee` (x 271.84–396.81), `ICF70_to_KF40` (KF face 442.02), NW40 centring ring and clamp, the O-ring seal `PALP/OringFixture.iam` (KF face 445.83, O-ring at 500.02, rear end 521.92), then `PALP/PALP-prototype.iam` in the seal.
- Bypass tee: side-port axis at x 334.33, pointing (0, 0.866, 0.5), that is, up and turned 30° toward +z, as on the stage. The side flange face is 62.48 from the probe axis. The branch carries an `ICF70_to_KF40`, with its KF face 107.70 from the axis, and an NW40 clamp; the bypass line beyond is not modelled.
- Far side: the CF150 gate valve (far face −217.60), `CF_152-70` (−217.60 to −237.44), the 12.7 spacer (to −250.14), and the ICF70 cross (120.6 face to face, centre −310.44). The cross is posed as in `hbn-target-mount/hbn-mount-icf70-station.iam`: the station's north (+y) is +x here, up stays up, and east is +z. Mount (e) sits on the −z (west) port with its ICF70–KF40 adapter, centring ring and clamp. `icf70-viewport-assumed.ipt` sits on the +z (east) port as the beam window.
- Probe gate: the installed `Hinge Angle` constraint (45°) does not drive the gate; it solves stale at 39.12°. Here it is suppressed and replaced by `Probe gate opening`: 39.12° (the installed pose) in [Primary] and PDP, 90° in PLD, where the leaf lies along the axis above the probe.
- Membrane: the PALP tip-flange face plus 1.15, carried by the `ASSUMED membrane clamp flange (CF34 tip flange copy)` as in the station. The `palp_origin_offset` constraint places the PALP origin at the membrane + 134.15.

| Representation | Membrane x | PALP origin x | Probe gate | Notes |
|---|---|---|---|---|
| [Primary], PDP | +23.31 | 157.46 | 39.12° | as the Permeation model state |
| PLD | −283.89 (26.55 from the cross centre, facing the slab) | −149.74 | 90° | 307.20 from PDP |

Checks, in `PIHTI-Suzuki-B4-2026-checks.json`:

- 66 constraints: the stale `Hinge Angle` suppressed, all others healthy in both representations. No missing references.
- Stroke: in PLD the PALP rear CF70 flange is still 16.80 short of the seal's rear end, so the membrane could go to −300.69. The O-ring sits 649.76 from the pipe front at PLD and 342.56 at PDP. The Ø34 section is 688.47 long. With the head drawn back behind the GV70 (front at +271.84, 254.88 back from PDP), the O-ring is still 87.7 onto the pipe.
- Tightest passages, as Inventor minimum distance to the probe: tee run bore 0.45 and GV70 Ø35 bore 0.50 (both on the Ø34 pipe); ICF70 cross north-port bore Ø36 1.50 (head, PLD); plasma box Ø40 1.96 (PLD); probe-side `CF_152-70` 2.05; far reducer 3.05; spacer 3.50; probe gate at 90° 15.25; CF150 GV 33.0. The hidden `anode-on-flange` comes to 3.91 from the pipe at PLD.
- Mount (e) to the probe: 12.67 at PLD, 313.9 at PDP.
- Interference, probe against everything else: the O-ring on the pipe (81.7, the seal squeeze) and the probe-window plates (see Pending). No other contact in either representation.
- Interference, added parts against the rest: none. Among the added parts, and confirmed in the owner's models: NW40 clamp jaws on KF flanges (113 on an ICF70–KF40, 124 on the seal's KF40 flange, 74.8 on the mount blank); OringFixture internals; mount (e) thread overlaps; the gate's hinge screws on a plasma-box screw (11.9). Inventor cannot analyse the tee against its bypass adapter in the installed stage either; they touch.

Parts on the line, for planning (vessel and internals as installed, not listed):

| Part | Flange series | Qty | Note |
|---|---|---|---|
| `CF_152-70` reducer | CF152 / CF70 | 2 | probe side and far side |
| `CF70-nipple-65mm` | CF70 | 1 | probe side |
| `Gatevalve_70_pneumatic` | CF70 | 1 | |
| `CF-70-Tee` | CF70 ×3 | 1 | bypass; moved from the bellows stage |
| `ICF70_to_KF40` | CF70 / KF40 | 3 | probe line, bypass branch, cross west port |
| NW40 centring ring | KF40 | 2 | seal joint, west port; the bypass KF joint has none modelled |
| NW40 clamp | KF40 | 3 | seal joint, bypass branch, west port |
| O-ring seal `OringFixture` | KF40 | 1 | owner-made, as in `pipe-o-ring-gauge-port-assembly` |
| `PALP-prototype` | CF70 rear, CF34 head | 1 | |
| ASSUMED membrane clamp flange | CF34 | 1 | stand-in: copy of the CF34 tip flange |
| CF150 gate valve | CF152 | 1 | envelope model, `Plasma Vessel_2026/gate_valve` |
| `cf70_hole_nipple` spacer, 12.7 | CF70 | 1 | from Hayashi's build; not confirmed |
| ICF70 six-way cross, 120.6 | CF70 ×6 | 1 | Hayashi `mini-vessel`, staging; 3 ports open (up, down, far end) |
| h-BN target mount (e) | KF40 | 1 | `hbn-target-mount/hbn-mount.iam` |
| `icf70-viewport-assumed` | CF70 | 1 | stand-in: no viewport model exists |
| CF152 gaskets | CF152 | 3 | not modelled: vessel–reducer, vessel–CF150 GV, CF150 GV–reducer |
| CF70 gaskets | CF70 | 9 | not modelled: reducer–nipple, nipple–GV70, GV70–tee, tee–adapter, tee–bypass adapter, reducer–spacer, spacer–cross, cross–west adapter, cross–viewport |
