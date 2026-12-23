# 3D Anatomy Atlas

Interactive 3D anatomy atlas that runs entirely in the browser (static files, no server, no build step). Male body: complete (BodyParts3D). Female body: partial reference (Human Reference Atlas), see the note shown in the app.

**Features**
- Orbit / zoom / pan with mouse or touch; tap a structure to select it, double-click to zoom to it
- Male / Female switch at the top (the female model combines the HRA female organs with male-derived bones fitted to it, and says so inside the app)
- 14 body-system layers with per-layer opacity (bones, cartilage and ligaments, muscles, arteries, veins, brain and nerves, heart, organs, skin...); each layer downloads only when first switched on
- Dissection photos: real cadaver dissections from the Bassett Collection (Stanford, CC BY-SA 4.0), each with its numbered key drawing, legend and a hide-names self-test
- Search across all structures (2,319 male, 1,686 female), also by former or alternative names; focus, isolate or hide any structure
- Full-resolution BodyParts3D 4.0 geometry (about 10 million triangles in the male body), with depth shading (ambient occlusion) once the view is still
- Optional "Prostate zones & ducts" layer (Human Reference Atlas, Visible Human Male)
- Pinned labels and "Save image": a PNG at up to 4x screen resolution with your labels, optionally on a white background for print
- Names checked against FMA and Terminologia Anatomica (TA2); every left/right label checked against the mesh position
- Region and direction shortcuts; sagittal / coronal / transverse section plane
- Quiz mode: "Find it" (click the named structure) and "Name it" (multiple choice), with a review list of missed structures
- **Question bank** (Quiz tab): original single-best-answer questions with explanations, by region, each linked to the 3D structures it is about (`data-qbank/`, English). Upper limb so far; more regions are being added.
- **Imaging** tab: 42 real cases with labelled structures: 19 CT (three adult whole-body scans, children aged 16, 9 and 3 years and an infant, head, head-and-neck CT angiography, neck, two chest, chest CT angiography, heart, heart and thoracic aorta, spine, two abdomen-pelvis, pelvis-and-legs CT angiography) and 23 MRI (two adult whole-body, a 1-year-old whole-body, a child's abdomen, brain 3D T1 and T2, neck, cervical, thoracic and lumbar spine, sacro-iliac joints, shoulder, elbow, wrist, chest, breasts, chest-abdomen, abdomen, female pelvis, hip, thigh, knee, ankle), plus frontal and lateral X-rays simulated from 14 of the CTs. Transverse, coronal and sagittal slices, CT window presets, brightness and contrast by right-drag, names on hover, structure list with "go to centre", and a "Test yourself" mode. TotalSegmentator v3.0.0 data, CC BY 4.0, see `ATTRIBUTION.md`. Each case (1-17 MB) downloads only when chosen; `tools/rad/` rebuilds `data-rad/`.

**Run locally**
```
python3 -m http.server 8000      # then open http://localhost:8000/
```
(Opening `index.html` directly from disk does not work because browsers block `fetch` and ES modules on `file://`.)

**Publish on GitHub Pages**: repository Settings → Pages → deploy from branch, then open `https://<user>.github.io/<repo>/` (files at the repository root).

See `ATTRIBUTION.md` for data licence and credits (CC BY 4.0 attribution must stay visible).

**Licence**: free and open source for students, teachers and anyone else. The code (`app.js`, `index.html`, `style.css`) is MIT (see `LICENSE`).
The anatomy data keeps the licences of its sources (CC BY 4.0 for BodyParts3D 4.0 and the Human Reference Atlas; CC BY-SA 2.1 JP for the six BodyParts3D 3.0 organs; CC BY-SA 4.0 for the added Z-Anatomy muscles); see `ATTRIBUTION.md`, and keep those credits when you reuse it.

