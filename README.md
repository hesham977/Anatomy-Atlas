# 3D Anatomy Atlas

Interactive 3D anatomy atlas that runs entirely in the browser (static files, no server, no build step). Male body: complete (BodyParts3D). Female body: partial reference (Human Reference Atlas), see the note shown in the app.

**Features**
- Orbit / zoom / pan with mouse or touch; tap a structure to select it, double-click to zoom to it
- Male / Female switch at the top (the female model combines the HRA female organs with male-derived bones fitted to it, and says so inside the app)
- 14 body-system layers with per-layer opacity (bones, cartilage and ligaments, muscles, arteries, veins, brain and nerves, heart, organs, skin...); each layer downloads only when first switched on
- Search across all structures (2,235 male, 1,610 female); focus, isolate or hide any structure
- Pinned labels and "Save image" (PNG with labels) for lecture figures
- Region and direction shortcuts; sagittal / coronal / transverse section plane
- Quiz mode: "Find it" (click the named structure) and "Name it" (multiple choice), with a review list of missed structures

**Run locally**
```
python3 -m http.server 8000      # then open http://localhost:8000/
```
(Opening `index.html` directly from disk does not work because browsers block `fetch` and ES modules on `file://`.)

**Publish on GitHub Pages**: repository Settings → Pages → deploy from branch, then open `https://<user>.github.io/<repo>/` (files at the repository root).

See `ATTRIBUTION.md` for data licence and credits (CC BY 4.0 attribution must stay visible).
