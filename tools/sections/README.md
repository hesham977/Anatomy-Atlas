# Real body sections (data-sec/)

How the pictures were made, in order: `step1` (photographs to 0.66 mm), `bones` (bone labels to one volume), `prep`, `seg`/`runseg` (organs and muscles on the CT, TotalSegmentator network in ONNX form), `reg`/`mask`/`mask2` (CT placed on the photographs, body cut out of the ice), `grid` (everything on one 1 mm grid), `man1`, `man2` (heart, great vessels, kidneys, spleen, pelvic organs outlined on the photographs from hand-placed key outlines), `final` (one label volume), `export`, `export_cs`, `boxes`.

- Photographs and CT: Visible Human Male, U.S. National Library of Medicine. 1,878 photographs, 1 mm apart; 927 are shown in the transverse plane (every second one; 1505, 2017-2020 and 2424-2435, lost or damaged at the saw cuts, are left out). In the coronal and sagittal pictures those gaps are filled from the neighbouring photographs.
- The blue ice and the blue paint that fills air spaces were made dark. Nothing else in the photographs was changed except size and a little brightness.
- Orientation: transverse sections are seen from below (the right side of the body is on the left of the picture).

## Female, leg muscles and brain (ui90)
- `muscle_models` cuts the University of Denver surface models into slices, `muscle_fit` finds their place on the photographs, `final2` merges them with the brain parts, `export_lab` writes the names (two bytes per point, `"b":2` in index.json).
- `brain/`: SynthSeg network in PyTorch form (`net`), run on the photographs; `parts` turns its labels into names; `fossa_m` and `fossa_f` hold the outlines of the brain stem and cerebellum.
- `female/`: the same steps for the Visible Human Female: `prep`, `off2` and `align` (level and position of the CT for each photograph), `mask2`, `grid`, `man` (organs outlined by hand), `arms`, `muscle_models`, `muscle_fit`, `final`, `export`.

## Arms, shoulders, neck and abdominal wall (ui91)
- `arms/keys_*.py`: outlines drawn for this atlas on photographs 10 to 30 mm apart (r/l: right and left arm, s: shoulder girdle, fw and flw: wrists; m/f: body). `prop` moves an outline to the nearest visible border, `vol` carries it from one key photograph to the next, `refine` draws an automatic outline to the borders seen on the photograph, `build` joins everything under one list of names.
- `models/run.py`: the open TotalSegmentator models for the neck, chewing and abdominal muscles, run on the CT that was laid on the photographs. `models/voxelman_*`: place and names of the VOXEL-MAN organs of the male (doi:10.5281/zenodo.15882019).
- Muscles that cannot be told apart on the photographs share one name (for example flexor digitorum superficialis and palmaris longus). The small muscles of the hand are named in groups (thenar, hypothenar, interossei and lumbricals). `mkh` holds the outlines of the hands, `handfix` moves the bones of the hands onto the photographs.
