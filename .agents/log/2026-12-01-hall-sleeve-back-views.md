# Full 65 mm Hall assembly with sleeve pulled back

## Goal and result

Owner requested the full assembly with the sleeve moved back, from a few angles.
Saved three colored offline views under
`ElectronicsBox/esp32-current-logger/review-views/`: front, opposite side and
elevated side. Linked them in the folder README. Both panels, every board and
all mounting hardware retain their assembled positions. Only the sleeve's three
mesh nodes move, 120 mm rearward, for visibility.

## Source and verification

Used the saved native STEP mirror of the selected
`Hall-current-inward-trial.iam` and its appearance-preserving GLB conversion.
Source hashes, the three moved nodes, fixed-node count, camera directions and
reproduction recipe are in `hall-65-sleeve-back-views.json` beside the PNGs.
All 819898 rendered triangles are retained. Visually inspected all three views.
This presentation pose does not establish a physical sleeve removal path.

Doctor/STEP review: selected assembly mirror current; zero blockers. Unchanged
archive baseline: 1123 current, seven stale and one missing out of 1131 native
files, as recorded in the preceding Hall correction log. No native CAD edits,
Inventor opens, or live desktop/browser access. Scratch remains outside Dropbox.

Whitespace and strict MkDocs gates pass. Notes check has only the two existing
missing-summary findings in the BoronProbe_2026 and Plasma Vessel_2026 READMEs.
