# Thesis configurations

One named Inventor assembly per student thesis: the PIHTI line as that thesis uses it, composed from the installed assemblies so any session can open it, check it and cut figures from its STEP copy. Names follow `PIHTI-<Name>-<degree>-<year>.iam`, where the year is the winter of the configuration (theses defended February 2027 carry 2026).

| Assembly | Thesis | Status |
|---|---|---|
| `PIHTI-Suzuki-B4-2026.iam` | Suzuki, B4: PALP probe at the plasma box and at the ICF70 cross, h-BN target mount (e) | rig of 10 December 2026; positional representations PDP and PLD |
| `PIHTI-Kawabata-M2-2026.iam` | Kawabata, M2: PALP with the Ni screen-membrane head | rig of 10 December 2026; positional representation PDP |
| `PIHTI-Mizuno-M2-2026.iam` | Mizuno, M2: MonotaRO bellows stage with the 1300 mm pipe | requested 2026-12-10 |

The STEP mirror (the `pihti-cad-step` folder beside the workspace) holds `thesis-configurations/<name>.iam.step` for the saved state and, for assemblies with positional representations, one file per representation in `thesis-configurations/<name>.iam.step-positional/<rep>.step`. The exports leave out components hidden in the active design view; for the assemblies composed from the installed line, that is the "No-Cage" view, without the cathode cage, the short cage or `anode-on-flange`.

## Frame and compass

All assemblies use the vessel frame of the installed line: origin at the plasma-vessel centre, +x toward the probe, +y up. In the room (Katsura C cluster, building 24, B wing), +x is East, −x West, −z North and +z South; Inventor's Top view shows North at the top. The ICF70 cross on the far side has its in-line port toward the vessel (East) and one in-line port West, which looks straight at the membrane. Its two side ports, North and South, are interchangeable: the laser enters through a viewport on one and mount (e) takes the other, whichever way the students set up the beam path. The assemblies put mount (e) North and the beam window South.

## Current rig

Both assemblies follow the line as photographed on 10 December 2026:

- West: the vessel's ICF152 port, `CF_152-70`, then the ICF70 cross bolted directly to the reducer. The CF150 gate valve is not fitted (see the upgrade numbers below).
- East: `CF_152-70`, the 114 mm CF70 nipple (`ContentCenter/CF-parts/CF70-nipple/CF70-nipple.iam`, as in the Permeation model state), `Gatevalve_70_pneumatic`, the CF-70 bypass tee straight on the GV70 (owner confirmed), `ICF70_to_KF40`, NW40 centring ring and clamp, the O-ring seal `PALP/OringFixture.iam`, and `PALP/PALP-prototype.iam` in the seal.

Positions along the axis, East side: `CF_152-70` 135.00–154.84, nipple 154.84–268.84, GV70 to 320.84, tee 320.84–445.81, adapter KF face 491.02, seal KF face 494.83, O-ring 549.02, seal rear end 570.92. The tee's side port has its axis at x 383.33 and points (0, 0.866, 0.5): up, turned 30° toward South, as it sat on the bellows stage. The bypass branch carries an `ICF70_to_KF40`, an NW40 centring ring and clamp (KF face 107.70 from the probe axis); the bypass line beyond is not modelled. West side: `CF_152-70` −135.00 to −154.84, cross −154.84 to −275.44, centre −215.14.

**Pending — ICF70 cross.** The cross is Hayashi's six-way `mini-vessel.iam` in the git-ignored `staging/hayashi` folder, so these assemblies open only where Dropbox carries that folder. Hayashi's own `experimental_setup.iam` and `Hayashi-probe/hayashi-setup-with-optics.iam` have a loose `cf70_hole_nipple` flange between the reducer and the cross. The rig has none now ("there might've been one. Not anymore."), so it is left out here; Hayashi's model stays as it is.

**Pending — viewports.** No ICF70 viewport model exists, in the workspace or in Hayashi's build. `icf70-viewport-assumed.ipt` stands in on the South side port (beam window) and, in Suzuki's assembly, on the West port.

**Pending — vessel ports.** In CAD the vessel's North (−z) port has only its own `UFC-152` flange, with the `Short-Cage` frame outside it (hidden in the No-Cage view), and the top (+y) port, where the rig has the big glass window, is open. CF gaskets are not modelled.

**Interference count.** Each `plasma-box-probe-window-mesh-holder` part carries a hidden construction body, `probe-window`, a 44 × 54 × 5 plate filling the opening of the visible `rib` ring. Inventor's interference analysis counts the hidden body, so it reports the PALP crossing both holders (up to 1005 mm³ each); its minimum-distance tool ignores it. Against the visible rings and the probe-side mesh the PALP clears by 6.16 mm at PDP and 5.08 mm at PLD. The mesh across the plasma box's far-side window is the hinged mesh gate, `probe-gate-with-spindel`, opened to 90° at PLD.

**Probe gate.** The installed `Hinge Angle` constraint (45°) does not drive the gate; it solves stale at 39.12°. The assemblies suppress it and add `Probe gate opening`: 39.12° (the installed pose) in [Primary] and PDP, 90° in PLD, where the leaf lies along the axis above the probe.

## PIHTI-Suzuki-B4-2026

The membrane sits on the PALP tip-flange face plus 1.15, carried by the `ASSUMED membrane clamp flange (CF34 tip flange copy)`. The `palp_origin_offset` constraint places the PALP origin at the membrane + 134.15. Mount (e) sits on the North side port with its `ICF70_to_KF40`, centring ring and clamp, posed as in `hbn-target-mount/hbn-mount-icf70-station.iam`.

| Representation | Membrane x | PALP origin x | Probe gate | Notes |
|---|---|---|---|---|
| [Primary], PDP | +23.31 | 157.46 | 39.12° | as the Permeation model state |
| PLD | −188.59 (26.55 from the cross centre, facing the slab) | −54.44 | 90° | 211.90 from PDP |

Checks, in `PIHTI-Suzuki-B4-2026-checks.json`:

- 71 constraints: the stale `Hinge Angle` suppressed, all others healthy in both representations. No missing references.
- Stroke: in PLD the PALP rear CF70 flange is still 63.10 short of the seal's rear end, so the membrane could go to −251.69. The O-ring sits 391.56 from the pipe front at PDP and 603.46 at PLD; the Ø34 section is 688.47 long. With the head parked behind the GV70 (front at +320.84) the O-ring is still 87.7 onto the pipe.
- Tightest passages, Inventor minimum distance to the probe: tee run bore 0.45 and GV70 bore 0.50 (Ø34 pipe); cross East-port bore Ø36 1.50 (head, PLD); plasma box 1.96 (PLD); probe-side `CF_152-70` 2.05; 114 nipple 2.5; far reducer 3.05; probe gate at 90° 15.25. The hidden `anode-on-flange` comes to 3.91 from the pipe at PLD.
- Mount (e) to the probe: 12.67 at PLD. Beam window 43.8 and West viewport 80.5 at PLD.
- Interference, probe against the rest: the O-ring squeeze (81.7 mm³) and the hidden `probe-window` bodies only. Added parts against the rest: none. Among the added parts, all inside received models: NW40 clamp jaws on KF flanges (113, 124, 74.8 on the mount blank), OringFixture internals, mount (e) threads, the tube of `CF70-nipple.iam` inside its flanges (2971 each), the GV70 body inside its flanges (166 each). Inventor cannot analyse the tee against its bypass adapter, in the installed stage either; they touch. The gate's hinge screws meet a plasma-box screw (11.9), as installed.

### With the CF150 gate valve

The CF150 valve between the vessel's West port and the reducer moves the cross 82.6 West: centre −297.74, PLD membrane −271.19, 294.50 from PDP. The deepest membrane depends only on the East side:

| East nipple | Deepest membrane | PLD in hand (CF150 in) | PLD in hand (as now) |
|---|---|---|---|
| 65 mm (installed MonotaRO line) | −300.69 | 29.50 | 112.10 |
| 114 mm (current) | −251.69 | −19.50: PLD not reached | 63.10 |

A CF34 nipple of length L between the PALP's front CF34 flange and the head adds L to the margin: L ≥ 39.5 gives 20 mm in hand with the CF150 valve and the 114 nipple. For L = 40, 50 and 70 (the PALP's own front nipple is `PALP/CF34-nipples-for-PALP/ICF34_70mmNipple.iam`) the O-ring sits 351.6, 341.6 and 321.6 onto the pipe at PDP, 47.7, 37.7 and 17.7 with the head parked behind the GV70, and 646.1, 636.1 and 616.1 at PLD. A catalogue ICF034 flange is Ø34: it clears the tee bore by 0.45, the GV70 by 0.50 and the cross's Ø36 port by 1.0, the same as the Ø34 pipe. Stock lengths are not recorded here. The PALP wiring through the extension is not modelled.

### Parts on the line

Vessel and internals as installed, not listed.

| Part | Flange series | Qty | Note |
|---|---|---|---|
| `CF_152-70` reducer | CF152 / CF70 | 2 | East and West |
| CF70 nipple 114 mm (`CF70-nipple.iam`) | CF70 | 1 | East |
| `Gatevalve_70_pneumatic` | CF70 | 1 | |
| `CF-70-Tee` | CF70 ×3 | 1 | bypass, straight on the GV70 |
| `ICF70_to_KF40` | CF70 / KF40 | 3 | probe line, bypass branch, North side port |
| NW40 centring ring | KF40 | 3 | seal joint, bypass branch, North side port |
| NW40 clamp | KF40 | 3 | seal joint, bypass branch, North side port |
| O-ring seal `OringFixture` | KF40 | 1 | owner-made, as in `pipe-o-ring-gauge-port-assembly` |
| `PALP-prototype` | CF70 rear, CF34 head | 1 | |
| ASSUMED membrane clamp flange | CF34 | 1 | stand-in: copy of the CF34 tip flange |
| ICF70 six-way cross, 120.6 | CF70 ×6 | 1 | Hayashi `mini-vessel`, staging; up and down ports open |
| h-BN target mount (e) | KF40 | 1 | `hbn-target-mount/hbn-mount.iam`, North side port |
| `icf70-viewport-assumed` | CF70 | 2 | stand-ins: South side port (beam window), West port |
| CF152 gaskets | CF152 | 2 | not modelled: vessel–reducer, East and West |
| CF70 gaskets | CF70 | 9 | not modelled: reducer–nipple, nipple–GV70, GV70–tee, tee–adapter, tee–bypass adapter, reducer–cross, cross–North adapter, cross–South viewport, cross–West viewport |

## PIHTI-Kawabata-M2-2026

The same current rig, without mount (e) and the viewports: the cross's other five ports are open. The PALP tip carries `Kawabata Probe Mods/screen-membrane/kawabata-screen-membrane.iam`. Its membrane, a Ni foil 21 mm across and 50 µm thick, modelled as Ø20 × 1.0, lies against the PALP tip-flange face; the screen carrier, ceramics and screws face the plasma. The membrane position is the foil's plasma-side face, 1.0 in front of the tip-flange face. The positional representation PDP (= [Primary]) puts it at +23.31, so the PALP origin is at 157.31; the head front reaches x −4.36.

Checks, in `PIHTI-Kawabata-M2-2026-checks.json`: 53 constraints, the stale `Hinge Angle` suppressed, all others healthy; no missing references. In PDP the head clears the plasma box by 2.92 and the hidden `anode-on-flange` by 3.91. The probe touches only the O-ring (seal squeeze) and the hidden `probe-window` bodies; the added parts touch nothing else. Fully inserted, the membrane would reach −251.54, 36.4 past the cross centre. The O-ring sits 391.71 from the pipe front at PDP.

Parts on the line: Suzuki's list without mount (e) and its adapter, ring and clamp, without the viewports, and with `kawabata-screen-membrane` (1) instead of the assumed membrane clamp flange. CF70 gaskets: 6.
