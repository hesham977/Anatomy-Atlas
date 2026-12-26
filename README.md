# 3D Anatomy Atlas

Interactive 3D anatomy atlas that runs entirely in the browser (static files, no server, no build step). Male body: complete (BodyParts3D). Female body: partial reference (Human Reference Atlas), see the note shown in the app.

**Features**
- Orbit / zoom / pan with mouse or touch; tap a structure to select it, double-click to zoom to it
- Male / Female switch at the top (the female model combines the HRA female organs with male-derived bones fitted to it, and says so inside the app)
- 14 body-system layers with per-layer opacity (bones, cartilage and ligaments, muscles, arteries, veins, brain and nerves, heart, organs, skin...); each layer downloads only when first switched on
- Dissection photos: real cadaver dissections from the Bassett Collection (Stanford, CC BY-SA 4.0), each with its numbered key drawing (names written beside the numbers), legend and a hide-names self-test
- **Real body sections**: photographs of a real body (Visible Human Male, U.S. National Library of Medicine) in the transverse (927), coronal (110) and sagittal (187) planes, with the CT of the same body on its own or blended in; the name of 194 structures appears under the pointer; outlines, names, self-test, find-it quiz, and a link from a structure to its 3D model
- **Dissect**: click structures away one by one and put them back
- Search across all structures (2,319 male, 1,686 female), also by former or alternative names; focus, isolate or hide any structure
- Full-resolution BodyParts3D 4.0 geometry (about 10 million triangles in the male body), with depth shading (ambient occlusion) once the view is still
- Optional "Prostate zones & ducts" layer (Human Reference Atlas, Visible Human Male)
- Clean picture by default: the name of a structure appears under the pointer (or the finger); **Names** shows every name beside the picture, **Test me** covers the names so the student uncovers them one by one. The same in the 3D body, the lectures, the brain views and the X-ray pictures
- Study card: bones list their bony landmarks (each one can be shown on the bone); muscles give origin, insertion, nerve and action, with origin (red) and insertion (blue) marked on the bones; links to the lectures about the structure
- Pinned labels and "Save image": a PNG at up to 4x screen resolution with your labels, optionally on a white background for print
- Names checked against FMA and Terminologia Anatomica (TA2); every left/right label checked against the mesh position
- Region and direction shortcuts; sagittal / coronal / transverse section plane
- Quiz mode: "Find it" (click the named structure) and "Name it" (multiple choice), with a review list of missed structures
- **Question bank** (Quiz tab): original single-best-answer questions with explanations, by region, each linked to the 3D structures it is about (`data-qbank/`, English). 537 questions in 15 sets.
- **Imaging** button: opens the separate Virtual Radiology Atlas (CT, MRI and X-ray cases with labelled structures).

**Run locally**
```
python3 -m http.server 8000      # then open http://localhost:8000/
```
(Opening `index.html` directly from disk does not work because browsers block `fetch` and ES modules on `file://`.)

**Publish on GitHub Pages**: repository Settings → Pages → deploy from branch, then open `https://<user>.github.io/<repo>/` (files at the repository root).

See `ATTRIBUTION.md` for data licence and credits (CC BY 4.0 attribution must stay visible).

**Licence**: free to use on the website. The program code is under the GNU AGPL 3.0. The questions, clinical cases, diagrams and other original scientific content are all rights reserved and need written permission for any other use (see `LICENSE`).
The anatomy data keeps the licences of its sources (CC BY 4.0 for BodyParts3D 4.0 and the Human Reference Atlas; CC BY-SA 2.1 JP for the six BodyParts3D 3.0 organs; CC BY-SA 4.0 for the added Z-Anatomy muscles, nerves, joints, lymph nodes and fasciae); see `ATTRIBUTION.md`, and keep those credits when you reuse it.

