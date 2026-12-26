# Real body sections (data-sec/)

How the pictures were made, in order: `step1` (photographs to 0.66 mm), `bones` (bone labels to one volume), `prep`, `seg`/`runseg` (organs and muscles on the CT, TotalSegmentator network in ONNX form), `reg`/`mask`/`mask2` (CT placed on the photographs, body cut out of the ice), `grid` (everything on one 1 mm grid), `man1`, `man2` (heart, great vessels, kidneys, spleen, pelvic organs outlined on the photographs from hand-placed key outlines), `final` (one label volume), `export`, `export_cs`, `boxes`.

- Photographs and CT: Visible Human Male, U.S. National Library of Medicine. 1,878 photographs, 1 mm apart; 927 are shown in the transverse plane (every second one; 1505, 2017-2020 and 2424-2435, lost or damaged at the saw cuts, are left out). In the coronal and sagittal pictures those gaps are filled from the neighbouring photographs.
- The blue ice and the blue paint that fills air spaces were made dark. Nothing else in the photographs was changed except size and a little brightness.
- Orientation: transverse sections are seen from below (the right side of the body is on the left of the picture).
