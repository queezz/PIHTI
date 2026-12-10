# Suzuki B4 thesis assembly

**Pending — viewports and vessel ports.** No ICF70 viewport model exists; `icf70-viewport-assumed.ipt` stands in on the cross's South side port and West port. In CAD the vessel's North and top ports are open.

**Pending — ICF70 cross.** The cross is Hayashi's `mini-vessel.iam` from git-ignored staging. CF gaskets are not modelled.

## Goal

The parent session asked for queezz's rule of 10 December: one named assembly per thesis, findable from the inventory. Suzuki's B4 configuration is the installed layout without the bellows stage, with the PALP probe in the O-ring seal. Behind the CF150 gate valve, the second ICF152 cross gives way to CF_152-70, the CF70 spacer and the ICF70 cross carrying mount (e) and the beam window. Two positional representations, PDP and PLD; STEP per representation; checks in numbers. Later the same day the parent added the CF-70 bypass tee (queezz: "It's the bypass connection. Important.") and a parts list for purchase planning.

## Decisions

- New folder `thesis-configurations/`, names `PIHTI-<Name>-<degree>-<year>.iam`. Kawabata and Mizuno confirmed M2 for theirs.
- Started from a file copy of `bellows-probe/PIHT-Bellows-probe-monotaro.iam` as installed. The owner had that assembly open, not dirty; I left it untouched. The copy opens as its own document.
- The cross pose maps the station frame of `hbn-mount-icf70-station.iam` to the vessel frame: north to +x, up stays +y (the bellows bed hangs below the probe axis), east to +z. Mount (e) is on −z, the viewport on +z.
- The reducer face sits where the L205 cross face was, x −217.60, mated 1.3 off the CF150 GV face at −216.30.
- Probe side: the existing ICF70_to_KF40 and NW40 clamp move behind the tee, and the clamp is now centred on its joint. The tee, its bypass adapter and clamp are placed from their stage poses (side port up, turned 30° toward +z) and constrained to the GV70 and the tee.
- The probe gate's `Hinge Angle` (45°) does not drive the gate: the gate stays at 39.12° whatever the value, and its occurrence moves freely by transform. A fresh angle constraint on the same faces, with a reference-vector solution about +z, drives it deterministically. The installed one is suppressed. PDP keeps 39.12°, PLD opens to 90°.
- Positional representations through `SetConstraintValueOverride` on `palp_origin_offset` and `probe_gate_opening`. [Primary] equals PDP.
- New part `icf70-viewport-assumed.ipt`, since the workspace has no ICF70 viewport. Its pane follows scan_tracer's assumption.
- Not run: `scripts/generate_readmes.py`. A full INDEX refresh rewrites many unrelated rows and breaks the encoded Kawabata link. I added one INDEX row by hand, as c65b747 did.

## Changed paths

- `thesis-configurations/` — `PIHTI-Suzuki-B4-2026.iam`, `PIHTI-Kawabata-M2-2026.iam`, `icf70-viewport-assumed.ipt`, their sidecars, `README.md` and the two checks files
- `hbn-target-mount/README.md` and the station and mount sidecars — room compass
- `thesis-configurations/PIHTI-Mizuno-M2-2026.iam`, its sidecar and checks file
- `INDEX.md`, `README.md`, `README_SHORT.md`, `.agents/REPOSITORY_MAP.md` — inventory entries
- `.agents/CHANGELOG.md`, `.agents/directions.md`, this log
- STEP mirror (outside git): `thesis-configurations/PIHTI-Suzuki-B4-2026.iam.step`, `…iam.step-positional/PDP.step`, `PLD.step`, `icf70-viewport-assumed.ipt.step`

## Verification

- 66 constraints, the stale hinge suppressed, all others healthy in [Primary], PDP and PLD; no missing references. The saved file reopens clean.
- PDP membrane +23.31, PLD −283.89 (cross centre −310.44 + 26.55). Travel 307.20.
- Stroke: in PLD the rear CF70 flange is 16.80 short of the seal's rear end (+521.92). The O-ring stays on the Ø34 pipe: 342.6 from the pipe front at PDP, 649.8 at PLD, of 688.5. Parking the head behind the GV70 leaves the O-ring 87.7 onto the pipe.
- Without the tee, the seal sits on the GV70's own adapter: margin 141.77, matching Kawabata's measured −425.6. With the tee behind that adapter plus a KF40–CF70 adapter, PLD is 77.4 out of reach.
- Minimum distances to the probe: tee bore 0.45, GV70 0.50, cross north-port Ø36 1.50, plasma box 1.96, CF_152-70 2.05, far reducer 3.05, spacer 3.50, mount (e) 12.67 (PLD), probe gate 15.25 (PLD, 90°), CF150 GV 33.0. The hidden anode-on-flange comes to 3.91 at PLD.
- Interference: probe against the rest only the O-ring squeeze (81.7) and the probe-window plates. The added parts against the rest: none. The overlaps among the added parts appear in the owner's models too: clamp jaws 113/124/74.8, OringFixture internals, mount threads, and the gate hinge screws 11.9. Inventor raises an error on tee against bypass adapter in the installed stage as well; they touch.
- STEP extents checked with OCP: PDP x up to 858.6, PLD up to 551.4.
- Doctor: queues unchanged. The new page flags the template name `Standard (in).iam`, inherited: the installed assembly's page shows the same. Notes gate: the 2 pre-existing findings. ruff clean, `git diff --check` clean, pytest 545 passed.

## Kawabata M2 (same day)

`PIHTI-Kawabata-M2-2026.iam` is built by the same composition on a fresh copy of the installed assembly. Kawabata asked for the probe side without the tee. I kept the tee so the two bellows-free assemblies describe the same line, and told the Kawabata session; `compose(tee=False)` gives the variant without it. Mount (e) and the viewport are left out. The head `kawabata-screen-membrane.iam` sits on the PALP tip flange with its membrane against the flange face. It is located by the membrane face, its cylinder axis, and an angle constraint for roll; a flush constraint for roll over-constrained the head's 57.7206 axis height. The membrane plane is the foil's plasma-side face, 1.0 in front of the tip flange, at +23.31 in PDP.

Checks: 51 constraints, the stale hinge suppressed, all others healthy. No new interference. The head clears the plasma box by 2.92 and the hidden anode by 3.91. Fully inserted, the membrane would reach −300.54. STEP copies: `PIHTI-Kawabata-M2-2026.iam.step` and `.step-positional/PDP.step`.

## Rebuild to the current rig (same day)

The owner answered the open points through the Dochi-Suzuki session, and then directly:

- Bypass tee: "Yes, on the GV70". It stays straight on the GV70.
- Spacer: "What spacer???", "Now we have a single proper part". The 12.7 part was a loose `cf70_hole_nipple:1` in Hayashi's `experimental_setup.iam`, a second flange in front of the cross's own port flange. It is out of the thesis assemblies. Hayashi's model is left as it is ("there might've been one. Not anymore.").
- Mesh: "Mesh gate? Yes." The solid `probe-window` bodies in the mesh-holder part are hidden construction bodies; the visible rings clear the PALP by 6.16 (PDP) and 5.08 (PLD). Inventor's interference analysis counts hidden bodies, its minimum distance does not.
- Orientation: queezz in this session: the room is C cluster, building 24, B wing, North at the top of the Top view. So +x East, −z North, +z South. The side ports are interchangeable ("Either side works"); mount (e) stays North, the beam window South. Station and thesis notes relabelled; the old station compass ("north" probe, "east" beam) was turned 90°.
- Rig: photographs of 10 December show no CF150 gate valve (the cross bolted to `CF_152-70` on the vessel's West port) and the 114 mm nipple on the East. Both assemblies were rebuilt from fresh copies of the installed assembly to that rig. The owner wants the CF150 valve back eventually; numbers for it are in the folder README.
- Figure review (Dochi-Suzuki): the assumed viewport had stray lumps in its bore. `p2()` takes millimetres; the bolt circle was entered in centimetres, so the six circles landed 2.9 mm from the axis as extra regions. The part was regenerated with a separate hole cut (33,840 mm³ flange, two STEP solids). A centring ring now sits in the bypass KF40 joint, with its roll left free; a roll flush over-constrained it and stalled the solve.

Composition notes: the GV70 keeps its installed 1.6° roll through a measured angle constraint, and the adapter-to-GV70 joint is deleted before the shift (setting the adapter transform otherwise re-solved the joint and tilted the valve). Checks: Suzuki 71 constraints, Kawabata 53, all healthy apart from the suppressed hinge; no new interference. PDP +23.31, PLD −188.59, 63.10 in hand (deepest −251.69); O-ring 391.56 onto the pipe at PDP.

## Mizuno M2 (same day)

Mizuno asked for the photographed rig: no CF150 valve, the 114 nipple, and the stage with the probe-side `ICF70_to_KF40`. `PIHTI-Mizuno-M2-2026.iam` is a fresh copy of the installed assembly with the stage kept. The stage is grounded at the top level, so it moves +49 with the GV70, adapter and clamp onto the 114 nipple. Toggling the stage occurrence's Flexible off and on re-solves its stale stored pose to the stage file's own Extended pose.

- Representations: Retracted, from the stage's Extended representation, and Full insertion, from the stage's Retracted representation, with the probe gate at 90°. Measured at full insertion: coupon −329.94 and head front −344.74. Both confirm Mizuno's estimates from the 6 November STEP shifted by 49: the head is 69.30 past the cross's West face and the coupon 114.80 past the centre.
- Growth and Measurement need stage representations that `bellows-probe/sliding-assembly-monotaro.iam` lacks (coupon = bellows sum − 581.94). That file has the owner's uncommitted edits and was not touched. Inventor also held those edits unsaved during the build.
- Head Ø35.09 (STEP mesh) against the GV70 bore Ø35.00: in CAD the head cannot pass the valve.
- Inventor's STEP writer keeps a flexible sub-assembly in its own pose, so the Full insertion STEP came out retracted. It is exported flat instead: the visible leaf parts at their world poses, through a scratch assembly outside Dropbox.
- Doctor read the iProperty comment "…that sliding-assembly-monotaro.iam does…" as a missing reference named by the whole sentence. The scanner accepts spaces in names, so prose that ends on a bare filename is taken as one name. The comment now gives the folder path, as Suzuki's does, which resolves. Scanner false positive left for the dedup tool.

## Next steps

- Owner: a real ICF70 viewport, what closes the vessel's North port, whether the CF150 valve returns, and the stage representations for Mizuno's Growth and Measurement.
- Measure the boron head and the GV70 bore.
