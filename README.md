# 3D Anatomy Atlas

Interactive 3D anatomy atlas that runs entirely in the browser (static files, no server, no build step). Male body: complete (BodyParts3D). Female body: partial reference (Human Reference Atlas), see the note shown in the app.

**Features**
- Orbit / zoom / pan with mouse or touch; tap a structure to select it, double-click to zoom to it
- Male / Female switch at the top (the female model combines the HRA female organs with male-derived bones fitted to it, and says so inside the app)
- 14 body-system layers with per-layer opacity (bones, cartilage and ligaments, muscles, arteries, veins, brain and nerves, heart, organs, skin...); each layer downloads only when first switched on
- **First picture**: the whole body in 3D (outline of the skin, bones and organs); the start page by regions is behind the button Regions
- Dissection photos: real cadaver dissections from the Bassett Collection (Stanford, CC BY-SA 4.0), each with its numbered key drawing (names written beside the numbers), legend and a hide-names self-test
- **Real body sections**: photographs of a real male and a real female body (Visible Human Male and Female, U.S. National Library of Medicine). Male: 927 transverse, 110 coronal and 187 sagittal sections, 440 named structures; female: 853, 102 and 179 sections, 416 named structures. The CT of the same body is in the Virtual Radiology Atlas; names under the pointer or beside the picture, outlines, self-test, find-it quiz, and a link from a structure to its 3D model; muscles of the arms, hands, shoulders, neck and abdominal wall named in both bodies
- **Dermatomes and skin nerves**: 32 dermatome and trigeminal areas and 43 skin-nerve areas painted on the male and female body, each with its roots, area and test point
- **Detailed models** (12, first in the enlarged models): a real cerebellum from a 9.4 T scan with all lobules and fissures, its midline section, the brain stem with every surface landmark and nerves III–XII, the vulva, the uterus with tubes, ovaries and broad ligament, types of hymen, imperforate hymen and hymenorrhaphy, clitoris (size and anomalies), female genital mutilation (WHO types), and anomalies of the uterus, vagina and vulva. Addresses: `#model=cbhd`, `cbsec`, `sthd`, `vulhd`, `femhd`, `hymen`, `hymrep`, `clit`, `fgm`, `uano`, `gano`, `vano`. Source: `tools/models/hd/`.
- **Where does it hurt?** (`bodymap.js`, `bodytext.js`; texts: `tools/bodyguide/`): tap a place on the body or choose a card and a window opens in the skin, with the structures below it named by arrows. 15 painful places (what can hurt, dermatome, referred pain, red flags, examination), 19 groups of muscles and 25 organs. For learning, not for diagnosis. Address: `#guide=pain.shoulder`, `#guide=mus.cuff`, `#guide=org.liver`.
- **Pathways, one by one**: 24 simple diagrams (`tractmap.js`), one for each tract. Address: `#tract=lcst`.
- **Names with arrows** on every 3D picture; one button (or the key N) hides and shows them.
- **Enlarged models** (11): tooth in its socket, end of the airway with alveoli, hepatic lobule, wall of the small intestine, kidney, nephron, ear, cochlea with the organ of Corti, eyeball, cavernous sinus, intervertebral disc; 209 named parts with a short text for each
- **Movements**: shoulder, elbow and forearm, wrist, hip, knee, ankle and foot, jaw, eye, walking and six exercises; bones turn about their joints, the muscles bend with them, and the chief and helping muscles are coloured with their nerves (male body)
- **X-ray, CT and MRI**: in the Virtual Radiology Atlas
- **Muscle attachments**: 20 bones or groups of bones in 3D with 337 places of attachment, origin red and insertion blue; turning, muscle cards, self-test, find-it quiz and a picture to save
- **Joints, sutures and sulci by name**: every joint of the limbs and trunk, the sutures of the skull, the facet joints and intervertebral foramina level by level, and the sulci and fissures of cerebrum and cerebellum, each as a named point on the 3D parts of both bodies
- **Bones to label**: 64 bones, each in 3D with all its landmarks: names, self-test and find-it quiz, English, Arabic and Latin names
- **Pulleys, digital sheaths and extensor expansions** of all fingers and toes, the heads of flexor digitorum superficialis and extensor carpi ulnaris, and finer arteries, veins and knee ligaments, on both bodies; named points on every vertebra, rib and bone of the hand and foot, and on nerves and vessels (roots, divisions, segments)
- **Regions of the body surface**: 74 regions on the male and the female body with Latin names
- **Real bones**: fourteen real human bones scanned in 3D (Eric Bauer, Elon University, CC BY 4.0) with their named landmarks; button Real bone on the page of the bone, `#plate=femur_r`
- **Reproductive** menu: female pelvis with pelvic floor and perineum (Stanford EdTech, CC BY 4.0), uterus, tubes and vagina opened, genital and urinary organs (Catherine Vallance, CC BY 4.0), the detailed vulva, ovary, clitoris and hymen, and the male organs layer by layer
- **The body apart** (`apart.js`, `#apart=sys`): the systems of the male or female body side by side; bones, muscles, heart, brain and organs laid out piece by piece, each piece moved by hand with undo (`#apart=skull`); male and female turning together (`#apart=both`)
- **Real ear**: a real right temporal bone (OpenEar, CC BY 4.0) with 24 parts; a plane cuts it in three directions and shows the photograph of the real slice with colours and names; the CT of the same bone is in the Radiology atlas
- **Library**: every named structure from A to Z with all the places where it is shown
- **Learning path**: 31 units with 307 short lessons on the 3D body, a quiz of the day and a 60-second round; progress is kept in the reader's own browser
- **Body in cubes**: the real male and female body as blocks of 2 or 4 mm that can be dug, cut and peeled
- **Myotomes**: C5 to T1 and L2 to S2, each with its muscles, movement to test, reflex and skin point (lecture 22 of Neuroanatomy)
- **13 interface languages** plus Latin structure names: English, French, Spanish, Portuguese, German, Arabic, Chinese, Japanese, Korean, Hindi, Italian, Turkish, Vietnamese
- **Dissect**: click structures away one by one and put them back
- Search across all structures (2,319 male, 1,686 female), also by former or alternative names; focus, isolate or hide any structure
- Full-resolution BodyParts3D 4.0 geometry (about 10 million triangles in the male body), with depth shading (ambient occlusion) once the view is still
- Optional "Prostate zones & ducts" layer (Human Reference Atlas, Visible Human Male)
- Every picture opens with arrows and names; **Show / hide names** (key N) hides them, and then a name appears under the pointer (or the finger), **Test me** covers the names so the student uncovers them one by one. The same in the 3D body, the lectures, the brain views and the X-ray pictures
- Study card: bones list their bony landmarks (each one can be shown on the bone); muscles give origin, insertion, nerve and action, with origin (red) and insertion (blue) marked on the bones; links to the lectures about the structure
- Pinned labels and "Save image": a PNG at up to 4x screen resolution with your labels, optionally on a white background for print
- Names checked against FMA and Terminologia Anatomica (TA2); every left/right label checked against the mesh position
- Region and direction shortcuts; sagittal / coronal / transverse section plane
- Quiz mode: "Find it" (click the named structure) and "Name it" (multiple choice), with a review list of missed structures
- **Question bank** (Quiz tab): original single-best-answer questions with explanations, by region, each linked to the 3D structures it is about (`data-qbank/`, English). 537 questions in 15 sets.
- **Imaging** button: opens the separate Virtual Radiology Atlas (CT, MRI and X-ray cases with labelled structures).

**Light version** (`lite.html`, `lite.js`, `sw.js`): all lecture notes, the questions without pictures and the cases, for phones, also without internet. After a change of lectures or questions run `python3 tools/build_lite.py`.

**Run locally**
```
python3 -m http.server 8000      # then open http://localhost:8000/
```
(Opening `index.html` directly from disk does not work because browsers block `fetch` and ES modules on `file://`.)

**Publish on GitHub Pages**: repository Settings → Pages → deploy from branch, then open `https://<user>.github.io/<repo>/` (files at the repository root).

See `ATTRIBUTION.md` for data licence and credits (CC BY 4.0 attribution must stay visible).

**Licence**: free to use on the website. The program code is under the GNU AGPL 3.0. The questions, clinical cases, diagrams and other original scientific content are all rights reserved and need written permission for any other use (see `LICENSE`).
The anatomy data keeps the licences of its sources (CC BY 4.0 for BodyParts3D 4.0 and the Human Reference Atlas; CC BY-SA 2.1 JP for the six BodyParts3D 3.0 organs; CC BY-SA 4.0 for the added Z-Anatomy muscles, nerves, joints, lymph nodes and fasciae); see `ATTRIBUTION.md`, and keep those credits when you reuse it.

