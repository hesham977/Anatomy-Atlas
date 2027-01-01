# Attribution

## Copyright of this atlas
&copy; 2026 Prof. Hesham N. Mustafa. This covers the interface, the software, the packaging and organisation of the data,
and the adapted female bone, cartilage and muscle models (`data-female/skeletal_h`, `connective_h`, `muscular_h`).
It does not cover the underlying anatomical data, which remain the property of their owners under the licences below
(BodyParts3D 4.0 and the Human Reference Atlas: CC BY 4.0; the six BodyParts3D 3.0 lung and liver meshes: CC BY-SA 2.1 Japan, see below).
Geometry packaged from other open-source work keeps its own licence as stated in this file.
The atlas is free and open source for students and teachers: the program code is released under the GNU AGPL 3.0; the original scientific content (questions, cases, diagrams, texts) is all rights reserved (see `LICENSE`); the data keep the licences listed below.

## Anatomy data
**BodyParts3D**, © The Database Center for Life Science, licensed under
[Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/).

- License page: https://dbarchive.biosciencedbc.jp/en/bodyparts3d/lic.html
- Dataset: https://dbarchive.biosciencedbc.jp/en/bodyparts3d/download.html (release 4.0)
- Reference: Mitsuhashi N, et al. BodyParts3D: 3D structure database for anatomical concepts. *Nucleic Acids Res.* 2009. https://doi.org/10.1093/nar/gkn613

BodyParts3D is an adult male reference anatomy. It does not represent every structure or every anatomical variant. It supplies the **Male** body of this atlas.

## Adaptations
Geometry in `data/` is rebuilt from the official full release `isa_BP3D_4.0_obj_99.zip` (2,229 OBJ meshes, 6.9 million triangles),
converted from millimetres / Z-up to metres / Y-up (X = x/1000, Y = z/1000 + 0.07811, Z = -y/1000 - 0.1), coincident vertices welded
and the source normals averaged. Changes to the shapes: (1) 14,270 stray triangles in 329 meshes were removed: tiny disconnected
fragments of 1 to 11 triangles, mostly 20 to 110 mm away from their structure (source artefacts; e.g. pieces of the right
sternocleidomastoid 11 cm from the muscle); (2) coarse meshes (under 1,500 triangles: small vessels, small bones, the testes,
epididymides, prostate...) were refined with PN-triangle subdivision (one level, two below 300 triangles): every original vertex
keeps its exact position and the new vertices lie on the curved surface given by the source normals, so silhouettes are smooth but
no shape is invented (manifest field `sm` = levels applied). Data are stored compactly: positions quantised to 16 bits within each
structure's own box (steps of about 0.01 mm), 8-bit normals.
Latin, French, Spanish and Portuguese names (`data/names.json`): Z-Anatomy (CC BY-SA 4.0) and TA98/TA2, corrected with `tools/fix_translations.py`.
Part names are the FMA/BodyParts3D English names, corrected as listed under "Scientific review"; the "Also called" line shows former names and alternatives (e.g. Fibularis = Peroneus).

## Peripheral nerves, joints and ligaments, lymph nodes, fasciae, bursae, tendon sheaths, muscle attachments, named points of the bones, some vessels (Z-Anatomy)
- Files: `data/` and `data-female/` `nerves_z`, `joints_z`, `nodes_z`, `fascia_z`, `attach_z`, `organs_z`, `endocrine_z`, `arterial_z`, `venous_z` (`.bin.gz`; `organs_z` male only) and `data-les/marks-*.json`.
- Source: **Z-Anatomy - The libre 3D atlas of anatomy**, https://github.com/Z-Anatomy, licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Credit: "Z-Anatomy (CC BY-SA 4.0), adapted". These files stay under CC BY-SA 4.0.
- Changes made for this atlas: fitted to the bones of the male and the female model, smoothed or simplified, names corrected against standard textbooks, muscle attachments laid on the bone surface (red origin, blue insertion), retinacula raised over their tendons.
- Drawn for this atlas from the standard anatomical course: phrenic nerve, inferior gluteal nerve, lumbosacral trunk, flexor retinaculum of the wrist, T1 root of the brachial plexus (from below the neck of the first rib, in front of it, to the inferior trunk; part of the Roots of brachial plexus models). Redrawn course on the BodyParts3D body: anterior and posterior tibial vessels, dorsalis pedis artery, fibular artery; popliteal vessels moved to their textbook order.
- Added in ui62, drawn for this atlas from the standard anatomical course: cervical plexus (loops of C1-C4), lesser occipital, great auricular, transverse cervical and supraclavicular nerves, ansa cervicalis; roots of the lumbar and sacral plexuses (L1-S4) with the lumbosacral trunk; C7 root of the long thoracic nerve; origins of the medial pectoral, axillary and medial antebrachial cutaneous nerves from their cords; links of the intercostal nerves with the thoracic spinal nerves; origin of the anterior interosseous nerve from the median nerve; saphenous nerve in the leg with its infrapatellar branch; great saphenous vein of the female model. Vessels and nerves that ran through bone were moved beside it (knee, clavicle, sternum, ribs, sacrum, foot and others).
- Female model, ui62: skull, face, hands, feet, right humerus and the soft tissues around them (adapted from the male model) were fitted again to the brain, eyes, teeth, first cervical vertebra and skin of the female reference body.
- Female model, ui63: muscles, tendons, ligaments, attachment areas, vessels and nerves of the forearm, hand, thigh, leg and foot (BodyParts3D CC BY 4.0 and Z-Anatomy CC BY-SA 4.0, adapted from the male model) were fitted again to the female bones and skin; the distal end of the femur was closed between the condyles; the nerves of the orbit (branches of the ophthalmic and oculomotor nerves, trochlear nerve, ciliary ganglion; BodyParts3D, CC BY 4.0) were added from the male model.
- Both models, ui63: drawn for this atlas: the oculomotor nerve through the cavernous sinus to its two branches and the abducens nerve to the lateral rectus. The brainstem and basilar artery of the male model were moved up to 4 mm back from the clivus, and small vessels and nerves that touched bone were moved beside it.
- Female model, ui65: clitoris, bulbs of the vestibule, lower urethra and vagina with their nerves and vessels (`RK_` parts) were drawn for this atlas (`tools/repro/clitoris.py`).
- Female model, ui66: muscles, ligaments, fasciae, attachment areas, vessels, nerves and lymph nodes of the trunk, neck, shoulder and hip region were fitted again to the female bones and skin; the intercostal muscles (BodyParts3D, CC BY 4.0) were added from the male model.
- Female model, ui67: stomach, esophagus, suprarenal glands and their vessels, muscles of the pharynx, lacrimal apparatus, tarsal plates, cartilages of the nose, lacrimal bones, inferior nasal conchae, common tendinous rings and the arteries of the brain were added (BodyParts3D, CC BY 4.0, adapted from the male model). The warped copies of the aorta, pulmonary trunk and laryngeal cartilages were removed: the woman's own (Human Reference Atlas, CC BY 4.0) are used, and the vessels, nerves and muscles joined to them were fitted to these. The diaphragm, the vault of the skull with the scalp, and the larynx region were fitted to the woman's own organs. In both bodies the second copy of the gastro-omental veins (Z-Anatomy) was removed.
- ui68: `data*/fib.bin.gz` + `fib.json` hold the direction of the muscle fibres and the tendons, computed for this atlas from the muscle surfaces and their attachment areas. Female model: segmental arteries and veins of the lungs, liver and kidneys, hepatic veins, right and left portal veins, mesentery, mesoappendix, transverse mesocolon (BodyParts3D, CC BY 4.0) and pleura, lesser omentum, mesocolon (Z-Anatomy, CC BY-SA 4.0) were fitted from the male model to the woman's own organs.
- ui69: all 3D files are stored in a compact form (`meshz.js`): same models and names, positions rounded to at most 0.02 mm, muscle fibres kept inside the muscle files. Female abdominal aorta: the open ends at the branch origins were closed.
- ui70: medial surface of the brain: the cut face of the white matter, which hid them, is left out, so that the corpus callosum (rostrum, genu, trunk, splenium), septum pellucidum, fornix, thalamus, hypothalamus and midbrain are seen and named.
- ui71 (second review of the pieces added in ui67-ui70): female model: the vessels of the lung segments and of the liver segments, the mesentery of the small intestine and the pleura were drawn anew for this atlas along the woman's own bronchi, segments, bowel and lungs (Human Reference Atlas, CC BY 4.0); the posterior inferior cerebellar arteries (BodyParts3D, CC BY 4.0) were completed; the arteries of the brain were laid on the brain's own surface; segmental renal arteries, lacrimal glands and the upper end of the esophagus were fitted. Both models: the BodyParts3D part named transverse mesocolon also held the parietal peritoneum of the posterior abdominal wall; it is now two parts with their own names.
- ui72: female model: the costodiaphragmatic recess was added to the pleura (lower border at rib 8 in the midclavicular line, rib 10 in the midaxillary line and rib 12 beside the vertebral column); arteries of the brain laid closer to the surface.
- `data-female/arterial_h.bin.gz`, `data-female/venous_h.bin.gz`: vessels of BodyParts3D (CC BY 4.0) adapted from the male model.

## Lectures (`lessons.js`, `data-les/`)
- Texts, tables and picture settings written for this atlas by Prof. Hesham N. Mustafa's project and checked against standard textbooks; no text or picture of any textbook or course slide is reproduced.
- **X-ray pictures** (`data-les/img/*.webp`): Mikael Häggström, M.D., Wikimedia Commons, [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/): normal hand, wrist, elbow, hip, knee and foot; reduced in size, names and lines added for this atlas. The shoulder and the ankle mortise are the Bassett photographs 88-2 and 178-5 (CC BY-SA 4.0, see below).
- **Drawn for this atlas** from the standard anatomical course, on the bones and vessels of the model: thoracic duct, cisterna chyli, right lymphatic duct, vagus nerves in the neck and chest with the esophageal plexus, recurrent, internal and external laryngeal nerves, cervical part of the sympathetic trunk, greater splanchnic nerves, conducting system of the heart, pericardium, ligamentum arteriosum, upper parts of the common carotid artery and internal jugular vein, cervical part of the internal carotid artery, superior thyroid, superior laryngeal, lingual, ascending pharyngeal, posterior auricular and superior thoracic arteries, lateral and medial cords of the brachial plexus with the roots of the median nerve.
- **Drawn for this atlas** from the standard anatomical course (abdomen and pelvis): lumbar and sacral parts of the sympathetic trunks, celiac and superior mesenteric ganglia, aortic (intermesenteric), superior and inferior hypogastric plexuses, hypogastric nerves, pelvic splanchnic nerves (`tools`-built meshes in `data*/nerves_z.bin.gz`). Plexuses are schematic.
- **Drawn for this atlas** (head and neck): paranasal sinuses, cavity of the pharynx (nasopharynx, oropharynx, laryngopharynx), tonsillar ring and parathyroid glands (`data*/organs_z.bin.gz`); shapes are schematic. Pictures `data-les/img/planes.webp` and `data-les/img/vert.webp` were made from the models of this atlas (skeleton: BodyParts3D 4.0, CC BY 4.0).
- **Names corrected:** the posterior papillary muscle of the left ventricle (male model) and the anterior papillary muscle of the right ventricle (female model) carried wrong names in the source models.

- ui104: `data-les/marks-*.json`: about 310 further named points of the bones, placed for this atlas on the BodyParts3D bones (articular facets from the contact of neighbouring bones) and carried over to the female bones; `data-les/plates/`: 64 single bones (BodyParts3D, CC BY 4.0) with these points (`tools/marks/`). `data-les/skinmap-r*.bin.gz`: 74 regions of the body surface, from the region patches of Z-Anatomy (CC BY-SA 4.0), carried over to the skin of both bodies, with a new outline of the female breast (`tools/skinmap/regions.py`). These files stay under CC BY-SA 4.0. Arabic and Latin names of the points and regions were written for this atlas (`tools/i18n/marks.txt`, `tools/i18n/regions.txt`).

## Muscles missing from BodyParts3D (Z-Anatomy)
76 parts per body (`data/muscular_z.bin.gz`, `data-female/muscular_z.bin.gz`, entries with `"s":"muscular_z"`): latissimus dorsi, rectus abdominis, pyramidalis, internal oblique,
transversus abdominis, quadratus lumborum, the muscles of mastication, the muscles of facial expression, occipitofrontalis with the epicranial aponeurosis, multifidus, dorsal interossei of the foot and extensor digitorum brevis.
- Source: **Z-Anatomy - The libre 3D atlas of anatomy**, https://github.com/Z-Anatomy/Models-of-human-anatomy, licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/); derived in part from BodyParts3D, (c) The Database Center for Life Science.
- Changes: exported from Blender, small meshes subdivided, and every part fitted to this atlas's skeleton with a smooth deformation computed from 137 matching bones and neighbouring muscles; names set to Terminologia Anatomica style. The female parts were then deformed to the female body: sex differences in muscle shape are not shown.
- Check: muscles present in both sources land on this atlas's own version within a median of about 1 to 3.5 mm when only the bones are used for the fit; the order external oblique, internal oblique, transversus abdominis (outside to inside) was confirmed around the abdominal wall. Small deep muscles (pterygoids, facial muscles) are schematic in the source.
- These two files, as adapted, are shared under the same licence, CC BY-SA 4.0. They are kept separate from the CC BY 4.0 data and are not part of the paid offline app.

## Dissection photographs (Bassett Collection)
Files in `data-gal/` (`index.json` and `img/`), built by `tools/build_gallery.py`. Shown in the "Dissection photos" section of the website only; they are not part of the paid offline app.
- Source: **Bassett Collection of Stereoscopic Images of Human Anatomy** (David L. Bassett, MD; photography William B. Gruber), Lane Medical Library, Stanford University,
  https://lane.stanford.edu/biomed-resources/bassett/, licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) as stated on the collection's pages.
- Each item keeps its Bassett number and links to its page in the collection. The titles, descriptions and numbered legends are the collection's own text, unchanged apart from spacing; where one number marks several structures, the "Upper pointer / Lower pointer" wording of the source is kept.
- Changes made for this atlas: on the numbered key drawings the names of the legend are written beside their numbers with thin coloured lines (added on top by the viewer; the drawing itself is unchanged; long remarks are shortened there and remain complete in the list). The adapted drawings are shared under the same licence, CC BY-SA 4.0.
- Changes: one image of each stereo pair is used; the black border of the photograph and the white border of the key drawing are cropped; both are converted to WebP. Nothing is drawn on the photographs.
- Region and topic filters come from the collection's own index. The photographs date from 1948 to 1962, and some legend terms follow the nomenclature of that time.
- These files, as adapted, are shared under the same licence, CC BY-SA 4.0.

## Lungs and liver (BodyParts3D 3.0)
The packaged 4.0 geometry does not include the lungs or the liver parenchyma. These six structures (upper, middle and lower lobes of the
right lung, upper and lower lobes of the left lung, and the liver; FMA7333, FMA7383, FMA7337, FMA7370, FMA7371, FMA7197) were taken from
**BodyParts3D release 3.0**, as published in the STL conversion at https://github.com/Kevin-Mattheus-Moerman/BodyParts3D.
Release 3.0 was published under *Creative Commons Attribution-ShareAlike 2.1 Japan*
(https://creativecommons.org/licenses/by-sa/2.1/jp/deed.en), credit line:
"BodyParts3D, Copyright 2008 Life Science Integrated Database Center licensed by CC Attribution-Share Alike 2.1 Japan".
These six meshes (files `data/respiratory.bin.gz`, `data/digestive.bin.gz`, entries with `"src":"BodyParts3D 3.0"` in `manifest.json`)
remain under that licence, and any adaptation of them must be shared under the same licence.
Adaptations: converted from millimetres / Z-up to metres / Y-up, placed in the 4.0 body by an approximate per-axis scale and offset
fitted on the ribs, sternum, thoracic vertebrae and clavicles (residual about 1-2 mm median on those bones), simplified to 12,000 triangles each with meshoptimizer.
Because 3.0 and 4.0 are different reference bodies, these organs are an approximate fit, not an exact registration: small overlaps with neighbouring 4.0 structures are expected.

## Female body (Human Reference Atlas)
The **Female** body (`data-female/`) comes from the **Human Reference Atlas (HRA) 3D Reference Object Library**, "3D Reference Organ Set for United, Female", **version 1.10**
(file `3d-vh-f-united.glb`, published 2026-06-15 on the HRA page), licensed under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/).
- Dataset DOI: https://doi.org/10.48539/HBM637.DWBM.744 (on 28 December 2026 the DOI did not open at HuBMAP; the library that holds it: https://humanatlas.io/3d-reference-library)
- Creators listed on the HRA page: Kristen Browne and Heidi Schlehlein; project lead Katy Boerner; internal reviewers Bruce W. Herr II and Ellen M. Quardokus; publisher HuBMAP, funded by the U.S. National Institutes of Health (OT2OD033756, OT2OD026671).
- Library: https://humanatlas.io/3d-reference-library (organ entries are also listed on https://3d.nih.gov/collections/40)
- The organs were built from the Visible Human Dataset of the U.S. National Library of Medicine (Spitzer V, Whitlock DG, 2002); the brain structures come from the Allen brain reference atlas (Ding SL, et al. 2016) and were mirrored and resized to fit the body.
- Adaptations here: the GLB was converted directly (node transforms applied, metres, Y-up, feet on the floor, coincident vertices welded and normals averaged), regrouped into body-system files, and large meshes reduced with meshoptimizer (skin 150,000 triangles, vessels 100,000, oral-cavity and fat meshes 40,000, everything else 50,000; structures below these limits are untouched, including all brain structures). Two landmark points were removed, unnamed parts (named "-" in the source) were named from their identifiers, and the label corrections below were made.
- **Kept from version 1.5:** version 1.10 contains only the ilium in the hip bone, so the eight pubis and ischium meshes (compact and trabecular bone, left and right) of version 1.5 (DOI https://doi.org/10.48539/HBM352.BTSQ.586) were kept to keep the hip bone complete. They are lower-resolution than the version 1.10 ilium (1,300 to 2,900 triangles each); positions agree with the version 1.10 ilium to within a millimetre or two.
- **Scope: partial.** Included: vertebral column (atlas to the sixth lumbar vertebra named in the source, with 48 disc and nucleus pulposus meshes), sternum and manubrium, sacrum, coccyx, hip bone, femur, tibia, fibula and patella with knee ligaments, 16 muscles (eye muscles and rectus femoris with its tendon); pelvic organs (uterus, ovaries, tubes, vagina), digestive tract with the oral cavity (teeth, gums, tongue, palate, salivary glands), urinary, respiratory, cardiac, vascular, lymphatic and sensory structures, the Allen brain parcellation, spinal cord, skin and breast. There is no skull, no rib cage and almost no muscle: for those use the Male body.

## Imaging section (CT, MRI, simulated X-ray)
Files in `data-rad/` (about 250 MB, 42 cases; each case downloads only when chosen), built by `tools/rad/` (`fetch_cases.py`, then `build_rad.py`).
- **CT** cases come from the *TotalSegmentator CT dataset* **version 3.0.0** (Wasserthal J, Department of Research and Analysis, University Hospital Basel),
  [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), DOI https://doi.org/10.5281/zenodo.22688904.
  Reference: Wasserthal J, Breit HC, Meyer MT, et al. TotalSegmentator: robust segmentation of 104 anatomic structures in CT images. *Radiol Artif Intell.* 2023;5(5):e230024. https://doi.org/10.1148/ryai.230024
- **MRI** cases come from the *TotalSegmentator MRI dataset* **version 3.0.0** (Wasserthal J, Akinci D'Antonoli T, University Hospital Basel),
  [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), DOI https://doi.org/10.5281/zenodo.22688334.
  Reference: Akinci D'Antonoli T, Berger LK, Indrakanti AK, et al. TotalSegmentator MRI: robust sequence-independent segmentation of multiple anatomic structures in MRI. *Radiology.* 2025;314(2):e241613. https://doi.org/10.1148/radiol.241613

| Modality | Case | Region | Sex | Age | Contrast / sequence | Labelled structures | Simulated X-ray |
|---|---|---|---|---|---|---|---|
| CT | `s0777` | whole body | m | 74 | contrast | 114 | yes |
| CT | `s1159` | whole body | f | 50 | contrast | 113 | yes |
| CT | `s0790` | whole body | f | 37 | contrast | 113 | yes |
| CT | `s1845` | whole body | f | 16 | contrast | 110 | yes |
| CT | `s1580` | whole body | m | 9 | no contrast | 114 | yes |
| CT | `s1621` | whole body | m | 3 | no contrast | 107 | yes |
| CT | `s1700` | whole body | f | <1 | no contrast | 111 | yes |
| CT | `s1194` | head | m | 19 |  | 8 |  |
| CT | `s0849` | head and neck CT angiography | m | 81 | contrast | 58 |  |
| CT | `s0021` | neck | m | 45 | no contrast | 62 | yes |
| CT | `s1278` | chest | m | 60 | no contrast | 89 | yes |
| CT | `s0788` | chest | f | 65 | no contrast | 98 | yes |
| CT | `s0115` | chest CT angiography | m | 51 | contrast | 90 | yes |
| CT | `s0977` | heart | m | 69 | contrast | 72 |  |
| CT | `s1052` | heart and thoracic aorta | m | 73 | contrast | 86 |  |
| CT | `s1338` | spine | m | 81 | no contrast | 89 |  |
| CT | `s0030` | abdomen and pelvis | f | 74 | no contrast | 78 | yes |
| CT | `s0119` | abdomen and pelvis | m | 42 | no contrast | 82 | yes |
| CT | `s1121` | pelvis and lower limbs CT angiography | f | 32 | contrast | 56 | yes |
| MR | `s1036` | whole body | m | 51 | T1 | 49 |  |
| MR | `s1112` | whole body | f | 34 | T1 | 47 |  |
| MR | `s0682` | whole body | f | 1 | T1 | 43 |  |
| MR | `s0854` | abdomen | m | 7 | T1 | 41 |  |
| MR | `s0055` | brain | m | 28 | T1 3D | 4 |  |
| MR | `s0761` | brain | f | 15 | T2 | 7 |  |
| MR | `s0378` | neck | f | 47 | T2 | 10 |  |
| MR | `s0428` | cervical spine | f | 38 | T2 | 9 |  |
| MR | `s0593` | thoracic spine | f | 45 | T2 | 22 |  |
| MR | `s0607` | lumbar spine | f | 66 | T2 | 30 |  |
| MR | `s0390` | sacrum and sacro-iliac joints | f | 50 | T1 | 24 |  |
| MR | `s0146` | shoulder | m | 44 | T1 | 8 |  |
| MR | `s0076` | elbow | m | 80 | T1 | 1 |  |
| MR | `s0431` | wrist | f | 81 | T1 | 0 |  |
| MR | `s0288` | chest | f | 50 | T1 | 30 |  |
| MR | `s0118` | breasts and chest | f | 49 | T2 | 11 |  |
| MR | `s0511` | chest and abdomen | m | 51 | BSSFP | 31 |  |
| MR | `s0219` | abdomen | m | 71 | T2 | 44 |  |
| MR | `s0206` | pelvis | f | 52 | T2 | 31 |  |
| MR | `s0557` | hip | m | 70 | T1 | 19 |  |
| MR | `s0398` | thigh | m | 47 | T1 | 14 |  |
| MR | `s0379` | knee | f | 51 | STIR | 1 |  |
| MR | `s0134` | ankle | m | 34 | T1 | 0 |  |

Sex, age and scanner settings are as listed in the datasets' `meta.csv`. "Contrast" is judged from the aortic attenuation (median above 150 HU).
MRI weightings are judged from the listed TR/TE and the image contrast (fat, fluid), as the datasets do not name the sequences.
- **Adaptations**: volumes reoriented to radiological display and cropped to the body; CT table and outside air set to -1024 HU; CT intensities stored in 8 bits by a
  piecewise-linear table (about 2.2 HU per step between -150 and 260 HU, coarser outside); MRI in-plane pixels no finer than 0.6 mm, intensities stored in 8 bits;
  in whole-body MRI the brightness of each acquisition station is matched to its neighbour at the join. Segmentations are merged into one label map;
  structures with fewer than 20 voxels in a case are left out. Label names are rewritten in TA/FMA English (e.g. "autochthon" = deep (intrinsic) back muscles).
- **Simulated X-rays** (`xr_*`): digitally reconstructed radiographs computed here from the CT cases marked above: parallel projection, attenuation from HU
  (bone boosted 1.6x above water), intravenous contrast removed from soft-tissue structures (capped at 55 HU), then large-kernel range compression and mild edge
  enhancement. For each pixel the labels give the two structures that attenuate the ray most. These are teaching images, **not acquired radiographs**.

## Code
- Viewer (`index.html`, `style.css`, `app.js`): written for this atlas.
- [three.js](https://threejs.org) (MIT), files in `vendor/` unmodified, see `vendor/LICENSE-three.txt`.

This atlas is an educational tool, not a diagnostic or surgical tool.

## Corrections made in this atlas
An automated check compared every Left/Right part name with the side of the body on which its mesh lies (1,744 sided parts; most apparent
mismatches are legitimate midline anatomy such as right-ventricle or coronary structures). Four labelling conflicts in the source data were
corrected here, based on mesh position only; please verify them against an atlas before relying on them:
- FJ1469 / FJ1469M: names of the whole flexor pollicis brevis swapped (the mesh named "Left" lay on the right side; the superficial-head meshes were already consistent).
- FJ2190: "Right fibular vein" renamed "Left fibular vein" (it lay on the left, like the other left fibular vein meshes).
- FJ3493 / FJ3589: left and right ascending lumbar vein names swapped.

### Fixes in the male data (layer assignment and duplicates)
- 14 muscles were stored in the Bones layer and are now in Muscles: peroneus (fibularis) longus, brevis and tertius, tibialis anterior and posterior, subscapularis and levator scapulae, left and right.
- The iliotibial tracts (fascia) moved from Bones to Cartilage & ligaments; the gingiva moved from Bones to Digestive. Teeth stay in Bones.
- Five exact duplicate meshes (identical FMA id, vertex count and position) were removed: second cricoid cartilage (FJ2769), second hyoid bone (FJ3201), second celiac artery (FJ2013), and second copies of the caudate-lobe and right-lobe branches of the right hepatic artery (FJ2386, FJ2394).

### Corrections in the female data
Left/Right labels were compared with mesh position (same method as above) on all 180 left/right pairs of non-brain structures and on every sided brain structure:
- **Brain parcellation:** all 205 sided structures with a mesh more than 8 mm from the midline lie on the opposite side from the one the source names (the Allen atlas was mirrored when it was fitted). Their sides were swapped (`_L` is shown as "Right", `_R` as "Left"); 282 brain names were rewritten in all, including unpaired structures, which carry no side.
- Swapped: the left and right round ligaments of the uterus (each lay on the other side) and the inferior pulmonary veins (the source label contradicts its own identifier; the identifier agrees with the position).
- **Wrong vessel type in the source labels:** `VH_F_inferior_mesenteric_vein` is labelled "Superior mesenteric artery" and `VH_F_superior_rectal_vein` "Superior rectal artery". Both are filed under the venous system and named by their identifiers here ("Inferior mesenteric vein", "Superior rectal vein"). Please check against an atlas.
- The source model has **six separate lumbar-type vertebrae** above a fused sacrum (the usual count is five; the sixth is likely a lumbarised first sacral segment or a donor variant, which cannot be told from the mesh alone). It is kept, because deleting it would leave a gap in the spine, and is labelled "Extra lumbar-type vertebra (donor variant; usually 5 lumbar)" with its disk renamed to match. Vertebrae L1 to L5 keep their standard names.
- Other label changes only add information (side, lobe, or a part suffix such as "(sup)" copied from the identifier) where several parts shared one label, and rename bone pieces labelled only "Compact/Trabecular bone tissue", "Mammalian cervical vertebra" or "Vertebral bone" to the bone they are.
Names were left unchanged where the position test cannot decide (midline or heart structures). Please verify all of these against an atlas before teaching from them.

### Male-derived structures fitted to the female body
The female parts labelled "adapted from male" (the "Bones", "Muscles" and "Cartilage & ligaments" layers each combine them with the HRA parts in one row; hover a row to see the split) (`data-female/skeletal_h.bin.gz`, `data-female/muscular_h.bin.gz`, `data-female/connective_h.bin.gz`; manifest ids starting with `H_`) are **not** Human Reference Atlas data. They (now carried to the full-resolution male geometry: the warp displacement known at every former vertex is interpolated to the new vertices; it reproduces the former fitted positions to within 0.1 mm) are the BodyParts3D 4.0 male skull, mandible, teeth, ribs, costal cartilages, clavicles, scapulae, arm, hand and foot bones, 391 male muscles (the 16 HRA female muscles are kept; the male eye muscles, the quadriceps duplicates, the cardiac papillary muscles and the three intercostal-muscle meshes are left out, because the warp tore the intercostals into ragged sheets) and the male cartilage and ligament structures that the female set lacks, moved onto the female body.
- Method: a thin-plate-spline warp fitted on paired landmarks (vertebra centres C1 to L5, sacrum, manubrium, lower sternum, femur, tibia and patella ends, iliac crest and wing, eyeball centres, and four lower-pelvis points per side: ischial tuberosity, front of the pubis, anterior and posterior superior iliac spines), with extra pinning points (a centre point and two rings around each femur and tibia axis) so that the legs and feet translate rigidly instead of stretching. Each arm is fitted in three segments (upper arm, forearm, hand) joined at the elbow and wrist: rotation and scale about each joint were fitted so that the male skin of the segment lies on the female skin (median skin distance 10 mm for the upper arm, 5 mm for the forearm, 9 mm for the hand).
- Limits: the shapes remain male shapes. Fine sex differences (mandibular angle, skull size and brow, rib-cage proportions, scapula and humerus size) are not represented, and the placement of the arm and hand bones is approximate (about 1 to 4 cm from the skin axis at some points). Please do not use these layers for measurements.
- Muscles: placed by the same warp, then pushed inward with a smooth, shared displacement field wherever they poke through the female skin (limit 3 mm inside the skin). After this, 0 of the 333 muscles other than the small hand and foot muscles have more than 20% of their vertices outside the skin; about 110 vertices of roughly 466,000 remain more than 3 mm outside (largest about 1 cm). The small hand and foot muscles are not constrained, because the female hand skin is mitten-shaped and the foot skin is flat, so they partly lie outside it. Thigh muscles are moved rigidly with the femur axis (blended into the pelvis warp above the groin), and the feet are yawed about a vertical axis through the ankle (full turn below the ankle, fading out 4 cm above it so the tendons that cross the ankle stay continuous) to match the female foot skin: the foot axis (calcaneus to second metatarsal) points straight forward like the skin (the angle that puts the most foot bone inside the skin; the male forefoot is wider than the female foot skin, so the lateral toes partly lie outside it), heel bone about 1 cm above the sole, talus seated under the tibia. (A first version of this step had lifted the foot skeleton by about 4 cm and pushed the talus into the tibia; it was corrected on 19 December 2026.) Known visible flaws: the hand bones are the male hand bones, scaled and carried with the forearm so the wrist stays straight, which leaves the finger bones slightly shorter than and medial to the female hand skin. The finger-like slips of the serratus anterior along the chest wall are real digitations present in the male source model too, not a fitting error. Muscle bellies are male shapes: the thigh, hip and chest-wall muscle volumes are approximate.
- Licence: BodyParts3D, see above.

## Prostate zones and ducts (Human Reference Atlas, male)
The optional layer "Prostate zones & ducts (detailed)" (`data/prostate_hra.bin.gz`, ids starting with `HRA_M_`) comes from the
**Human Reference Atlas 3D Reference Object Library**, Visible Human Male prostate, release v1.3 (`VH_M_Prostate.glb`,
https://github.com/hubmapconsortium/ccf-releases), licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). HuBMAP, funded by the U.S. National Institutes of Health.
- Included: peripheral, transition and central zones and anterior fibromuscular stroma (left and right parts), prostatic ducts, prostatic utricle, seminal colliculus and ejaculatory ducts. Not included: the source's base and apex surfaces (regions, not separate tissue), its seminal vesicles (they overlapped this body's bladder) and its vas deferens pieces (left/right labels contradict their position).
- Placement: the source pelvis (sacrum and hip bones) was fitted onto the BodyParts3D pelvis by a similarity transform (scale 0.935, median surface distance 2.5 mm); the prostate set received the same transform (its real size and orientation are kept: 28 x 34 x 29 mm) and was then moved 7 mm down so that it meets the bladder neck without entering the bladder. The BodyParts3D urethra passes through it, about 3 mm from its centre.
- It comes from a different person than the rest of the male body: junctions with this body's ductus deferens and seminal vesicles are approximate (gaps of up to about 7 mm). While the layer is shown, the BodyParts3D prostate is hidden.

## Display (December 2026)
No texture images are used. Each mesh carries a baked per-vertex cavity value (computed from the geometry: grooves, sutures,
foramina and muscle borders are darkened, ridges lightened); bones get a fine procedural surface grain computed on the GPU from
the position (no image, no third-party material); cartilage (costal cartilages, intervertebral discs, menisci...) is shown
blue-grey and teeth as enamel, so they stand apart from bone; depth shading (ambient occlusion) is added once the view is still.

## Scientific review (December 2026)
All 2,235 male and 1,610 female structure names were checked against the Foundational Model of Anatomy (FMA 5.1, via EBI OLS),
Terminologia Anatomica 2nd ed. (TA2, FIPAT 2019) and TA98, and every left/right label was checked against the mesh position.
Changes (the former name stays searchable and is shown as "Also called"):
- **Side labels swapped to match the meshes (male):** brachium of the left/right superior colliculus; left/right middle pharyngeal constrictor.
- **Layer:** the lacrimal bones and inferior nasal conchae moved from "Eyes & ears" / "Respiratory" to "Bones".
- **Female brain:** 14 unpaired midline structures that the source splits in two (pineal body, third and fourth ventricles, cerebral aqueduct, corpus callosum, anterior commissure, vermis, hypothalamus and its regions, midline nuclear complex, central canal) are named "X (left half)" / "X (right half)" instead of "Left X" / "Right X". Amygdaloid and thalamic nuclei got their parent structure in the name; run-together synonyms were put in parentheses; source codes (FuGt, Fl, Tl) were removed; spelling fixed (perichondral, Heschl's).
- **TA terms:** e.g. brachiocephalic trunk, quadratus plantae, supreme intercostal artery, suprarenal gland, vermiform appendix, terminal ileum, ductus deferens, superior/inferior lobes of the lungs, anterior papillary muscle of the left ventricle (FMA 7264), intervertebral disc, permanent (not "secondary") teeth, "Set of ..." prefixes dropped; capitalisation unified (it had split 15 structures into two names).
- **Female identifiers (not shown in the viewer):** FMA ids of the round ligaments of the uterus and of the inferior pulmonary veins swapped to match the names; inferior mesenteric vein, superior rectal vein and ileocolic artery given their own UBERON ids.
- **Display:** colours are now identical for each left/right pair (an integer-overflow bug had tinted all left-side structures).

- **Second review against standard textbooks and atlases (23 December 2026):** male and female part names corrected where the mesh shape and course did not fit the source label (for example deep femoral, medial and lateral circumflex femoral and fibular arteries, segmental vessels of the lungs, liver segments, parts of digastric, eight brain regions on each side in the female, anterior and posterior walls of the uterus, main and accessory pancreatic ducts); five duplicate male meshes removed from the list (2,243 parts remained before the Z-Anatomy muscles were added).
- **Imaging labels:** in CT s1621 the vertebral ends of ribs 8 to 12 were renumbered; two impossible source labels were removed (prostate in the female infant s1700, gluteus maximus at the shoulder in s1278).

## Histology and embryology

Histology and embryology are separate, non-commercial websites with their own repositories and licences:
[Virtual Histology Atlas](https://hesham977.github.io/Virtual-Histology-Atlas/) (`hesham977/Virtual-Histology-Atlas`) and
[Virtual Embryology Atlas](https://hesham977.github.io/Virtual-Embryology-Atlas/) (`hesham977/Virtual-Embryology-Atlas`).
None of their images are in this repository or in the paid offline app; the 3D atlas only links to them.

### Detailed brain regions in the male body, and a label correction in the source brain (ui19)
- The optional layer "Brain regions (detailed atlas)" (`data/brain_hra.bin.gz`, ids starting with `HB_`) is the Human Reference Atlas brain v1.3 (Browne K, et al.; CC BY 4.0), built from the Allen Human Reference Atlas - 3D, 2020 (Ding SL, et al. 2016; CC BY 4.0 since 1 Sept 2022). It was fitted to the BodyParts3D brain of this body with a scale-and-shift fit on 45 matching structures (median difference 5 mm; no left-right shear, so the midline is kept) and scaled front-to-back to stay inside the outline of the original brain. Region borders are therefore approximate, as in any atlas fitted to another head. While the layer is on, the BodyParts3D brain parts it covers are hidden; the BodyParts3D medulla oblongata, cranial nerves, optic pathway, choroid plexus and tentorium stay visible.
- **Label check (male and female):** every mesh of the source file was compared with the Allen annotation volume (centre and size of each of the 141 labels; median agreement 0.95 mm, script `tools/check_brain_labels.py`). Eight structure names sit on the wrong mesh in the source file, on both sides, each more than 27 mm from its label and within 3 mm of another label: source "frontal pole" is the optic radiation; "optic radiation" is the posteroventral putamen; "posteroventral putamen" is the paracingulate gyrus; "paracingulate gyrus" is the frontomarginal gyrus; "frontomarginal gyrus" is the perirhinal gyrus; "perirhinal gyrus" is the atrium of the lateral ventricle; "atrium of lateral ventricle" is the rostral gyrus; "rostral gyrus" is the frontal pole. Both bodies show them under the name of the label they match (the female body already did; this check confirmed it independently).

### Dissection photo gallery: full collection and review (ui21)
- All photographs of the Bassett Collection that the source serves (1,560) are covered. The source shows 92 of them twice, in two regions; each of these is kept once, listed in both regions, with both source numbers, and the labels of the two versions were compared number by number. The gallery therefore has 1,468 different photographs (one item, HD.B.0074.008, returns "not found" at the source).
- **Terminology:** the author's titles, descriptions and legends are unchanged. Where they use an older name (the collection was finished in 1962), a "Current terminology" box under the legend gives today's name (list in `tools/terms.py`, about 110 old terms; 523 photos have at least one). The box is hidden in self-test mode.
- **Topics:** the topic of each photo (muscles, bones and joints, vessels, nerves, brain) is now taken from its own title and legend text instead of the source's index; "Brain" is used only for photos of the head. Regions still come from the source's index.
- Not done: the position of each number on each drawing was not re-checked against the photograph; that part relies on the author.

### Imaging moved out (ui21)
The CT, MRI and X-ray cases (`data-rad/`, about 250 MB) are no longer part of this site. They live in the Virtual Radiology Atlas (https://hesham977.github.io/Virtual-Radiology-Atlas/), which carries their credits; the Imaging button opens it.

### Reference review of the new content (ui22)
- **Brain regions and added muscles:** the 180 distinct names were searched in ten reference books (Gray's Anatomy 42e, Moore 9e, Snell regions 10e and neuroanatomy 9e, Blumenfeld 3e, Netter, Gray's Clinical Neuroanatomy and three neuroanatomy atlases). 124 occur word for word; the other 56 were checked one by one. Seven groups of brain names were reworded to book usage (`tools/fix_brain_names_ui22.py`): basilar pons, pontine tegmentum, deep cerebellar nuclei, midline nuclear complex of thalamus, paracentral lobule rostral/caudal part, pyramid of medulla oblongata, tegmentum of medulla oblongata.
- **Gallery legends:** the 8,677 distinct legend names were matched against 34 reference books. Names not found word for word that occur three or more times were read one by one; the rest were screened by a vocabulary check. Result: about 285 older terms now get a "Current terminology" note (some only in the body region where they apply), and about 110 spelling or scanning errors in the source text were corrected word by word (`tools/terms.py`). 921 photos carry at least one note. The 22 photos whose legend the source translated from Latin say so.
- Still relies on the author: names used once or twice were not read one by one, and the position of the numbers on the drawings is under review separately.

### Gallery label corrections (ui23)
The author's legends are shown with these corrections (single labels in `tools/fixes.json`, general rules in `tools/build_gallery.py`):
- **Text attached to the wrong photo at the source:** photos 73-7 and 74-1 to 74-6 carried the text of the neighbouring photo. Each now has the text that matches its own drawing.
- **Two list items merged at the source**, which shifted or hid later numbers: 35-2, 133-4, 136-2, 170-6, 186-2, 221-5. The missing number 31 (spine of scapula) was added in 75-6; in 205-1 the drawing skips 27, so the last two names moved to 28 and 29.
- **Wrong structure or number:** 24-7 no. 8 is the facial nerve; cranial nerve numerals in 29-6, 30-2, 55-5, 218-3; vertebra numbers in 32-7 (nos. 14, 18, 19, 21, 24, 26); 24-5 no. 23; 24-6 no. 10; caption reference in 184-4.
- **Wording and spelling:** "tectal part of column of fornix" is given as "covered part (pars tecta)"; scanning errors corrected.
- **Headings counted as numbers at the source (ui24):** in 62-6, 62-7, 63-1, 85-6, 85-7, 87-1, 87-2, 87-3, 175-5 and 175-6 the words "Humerus", "Radius", "A. Malleus", "Thumb" etc. took a number, so every name was shifted. They were removed from the numbering; bone names are now written in front of each structure.
- **Two lists mixed at the source (ui24):** 43-4 also carried the 12 names of 43-3; only its own 9 are kept.
- **Photo orientation (ui24):** 42-6 (ethmoid bone) was stored upside down relative to its drawing and has been rotated by 180 degrees.
- **Other names (ui24):** 41-4 no. 9 is the jugular process; the thumb has a distal, not a middle, phalanx (87-3 no. 4).
- **"Medial" and "middle" mixed up in the source's English translation (ui25):** corrected wherever only one of the two is possible, e.g. middle temporal and middle frontal gyrus, middle cerebral artery, middle cranial fossa, middle nasal concha; medial cutaneous nerves of the arm and forearm, medial cord of the brachial plexus, medial palpebral arteries, median aperture of the fourth ventricle.
- **Trochlea (ui25):** in the orbit photos 53-3 to 57-1 the pointer on the trochlea was labelled only "superior oblique muscle".
- **Repeated photos compared (ui25):** about 90 photos occur twice in the collection; where the two legends disagreed the label was checked on the photo: 2-7 no. 6, 80-7 no. 19, 126A-6 and 220-5 no. 3, 131-6 no. 15, 156-2 no. 3, 181-3 no. 13, 185-2 no. 4, 218-7 no. 15, 79-1 no. 13. Not decided: 89-3 / 115-2 no. 15.
- **Spelling and scanning errors (ui25)**, e.g. rectus femoris (printed "lemons"), iliac crest, orbicularis oris (49-4), roman numerals, unclosed brackets; legend of 72-4.
- **Photos adapted (ui25):** in 185-1, 185-2, 186-7, 187-1, 188-3, 191-1 and 191-3 the brightest areas had lost their red channel in the scan and showed as cyan; their colour was restored from the surrounding tissue (changed version, CC BY-SA 4.0).
- **"Colli" (of the neck) translated as "superficial" at the source (ui26):** corrected to cervical fascia, transverse cervical artery, vein and nerve, and cervical branch of the facial nerve in the neck, shoulder and back photos.
- **Levator, not depressor, anguli oris (ui26):** 63-5 no. 8, 63-7 no. 3, 64-1 no. 3, 66-6 no. 9, 66-7 no. 13, 67-1 no. 8, 71-3 no. 26 (muscle of the canine fossa, below the infraorbital foramen). 63-7 no. 6 is the superior labial artery.
- **Other names (ui26):** 58-3 no. 11 meridional fibres of the ciliary muscle; 60-4, 60-5, 60-6 semicanal of tensor tympani, fossae of the oval and round windows, prominence of the lateral semicircular canal; 58A-2 to 58A-7 names left in Latin or badly translated; 63-6 no. 17 ramus of mandible. The caption of 57-3 was a copy of 57-2 and was removed.
- Status: numbers and pointers have been compared by eye with the photograph for all photos (1-1 to 221-7). For all photos the highest number on the drawing was compared with the number of names (text recognition, and by eye where it failed).

## Brain sections, lobes, functional areas and ventricles
- Label volume `data/brain_vol.bin.gz`: Allen Human Reference Atlas, 3D, 2020 (Allen Institute for Brain Science), CC BY 4.0, resampled to one byte per voxel.
- Added by this atlas with position rules inside that volume (they are not separate structures in the source): the internal capsule and its limbs, external and extreme capsules, parts of the corpus callosum and fornix, septum pellucidum, interthalamic adhesion, forceps minor and major.
- Functional areas with Brodmann numbers are approximate: they follow the gyri of the source, not cytoarchitectonic borders.

## Spinal cord, nerve roots, cranial nerves, nuclei and tracts (ui40)
- `data/cord.bin.gz`, `data-female/cord.bin.gz` (ids `CORD_`): drawn for this atlas by `tools/build_cord.py` (with `track.py`, `spine.py`, `canal.py`). No picture or mesh of another atlas or book was copied.
- **Cord and roots:** the axis of the vertebral canal, the intervertebral foramina and the anterior sacral foramina were measured on each model's own vertebrae; the 31 pairs of roots leave through them. Male segments use the vertebral levels of the Human Reference Atlas female cord (Visible Human Female, CC BY 4.0), which is kept for the female body. Calibre of roots and filum is schematic. The female donor has an extra lumbar-type vertebra; the pair below it is named S1.
- **Cranial nerves, nuclei and tracts:** schematic shapes placed inside the Allen Human Reference Atlas 3D 2020 brain (CC BY 4.0); every nucleus was checked to lie in its part of the brain stem and every cisternal nerve course to lie outside the brain tissue of the label volume.
- **Cross-sections of the cord** (`cordsec.js`): original schematic drawings.

## Reproductive system (ui41)
- `data*/reproductive.bin.gz` (whole organs) and `data*/repro_s.bin.gz` (sections and dissections for the study view) were drawn for this atlas with `tools/repro` from mathematical solids. No picture or mesh of another atlas, book or website was copied. They replace the BodyParts3D male and Human Reference Atlas female reproductive meshes; prostate zones in the optional layer are still those of the Human Reference Atlas (CC BY 4.0).
- Position and size were set on each model's own bladder, pelvis, skin, rectum and deferent ducts. The course of the ductus deferens follows the BodyParts3D duct (CC BY 4.0).
- Schematic by intent: small ducts, tubules, follicles, vessels and fascial layers are drawn thicker than in life; all stages of the ovarian cycle are shown together; in the opened uterus the vagina is drawn in line with the uterus.

## Real female pelvis from MRI (ui42)
- `data-female/pelvis_mri.bin.gz` (ids `MR_`): "Bony Pelvis, Supply, Organs from MRI" by audreybyrd, Sketchfab, 2022, https://sketchfab.com/3d-models/bony-pelvis-supply-organs-from-mri-8c12064abe744fc7b13fe9aded2d4b02, licence CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Source: high-resolution MRI of a 25-year-old woman, Oklahoma State University Biomedical Imaging Laboratory and OSU Center for Health Sciences Neuroanatomy Laboratory.
- Changes made here (`tools/mri/build_mri.py`): meshes simplified and lightly smoothed; left and right sides separated; the single meshes of the arteries, of the nerves and of the uterus, tubes and vagina divided into named parts by position. The names of the arterial and nerve parts are ours, not the author's.

## Neuroanatomy pictures and diagrams (ui46)
- `data/neuro.bin.gz`, `data-female/neuro.bin.gz` (ids `NV_`): arteries, veins and sinuses, pathways, nuclei and association fibres drawn for this atlas by `tools/build_neuro.py` and placed in the brain of the Allen Human Reference Atlas, 3D 2020 (CC BY 4.0). Courses and calibres are schematic.
- `neuroshape.js`: outlines cut from the same Allen reference brain by `tools/build_shapes.py`.
- `neurofig.js`: diagrams, tables and lecture topic list written and drawn for this atlas. No picture or text of a book, lecture or website was copied.
- `data-qbank/neuro.json`: 42 further questions written for this atlas (`tools/add_neuro_questions.py`).
- Checked against reference books (ui47): the 42 questions and the main statements of the diagrams and tables were compared with Snell's Clinical Neuroanatomy 9e, Blumenfeld 3e, Gray's Anatomy 42e, Gray's Clinical Neuroanatomy, Haines 9e and embryology textbooks; differences were corrected.
- Names with leader lines on every 3D view of the body systems (ui48, `names3d.js`): the program measures which structure is visible at each point of the picture and ends the line on its widest visible part, so the name always comes from the model part under the pointer. Small neighbours share one name on the whole body (for example Ribs, Carpal bones) and get their own names when enlarged.
- ui73: cerebellum in detail (lobules, fissures, folia, midsagittal section with the arbor vitae), choroid plexus, cisterns and the way of the cerebrospinal fluid: drawn for this atlas on the Allen Human Reference Atlas 3D 2020 brain (CC BY 4.0), scripts tools/build_cbl.py and tools/build_csf.py.
- ui74: the additions of ui73 were compared with Gray's Anatomy 42e (Fig. 29.3), Gray's Clinical Neuroanatomy, Snell 9e and Thieme 3e; numbers of the lingula, central lobule and tuber corrected; two more fissures named.
- ui75: surface arteries of the woman's brain led again through the free space between the gyri; segmental vessels of her lungs and liver drawn again so that every branch ends in its own segment; cerebellopontine and lumbar cisterns added; a random sample of 100 items of the anatomy atlas compared with reference books (one correction).
- ui76: Tractology (`tracts.js`, `tools/build_tract.py`, ids `NV_y_`): 24 pathways, each drawn on its own, neuron by neuron. Original drawings and text for this atlas, placed in the Allen Human Reference Atlas 3D 2020 brain (CC BY 4.0); order of the neurons, crossings and endings compared with Snell 9e and Gray's Clinical Neuroanatomy. Courses and calibres are schematic.
- ui77: the pathways of the special senses, face and pupil compared with Snell 9e, Gray's Clinical Neuroanatomy and Blumenfeld 3e; third-order neuron of the auditory pathway corrected (superior olivary nucleus); notes added where books differ.
- ui78: the text card of the pathways no longer covers the picture when the interface is Arabic or Persian.
- ui79: anatomical variations: 14 original schematic drawings and a table (circle of Willis, arch of the aorta, coronary dominance, hepatic, cystic, renal, obturator, limb arteries, bile ducts, appendix, sciatic nerve, brachial plexus, thyroid), a new lecture and links from the related topics; frequencies compared with Moore 9e, Grant 14e and Gray 42e. Note on checking and continuous updating added to the footer.
- ui85: `data/variants_z.bin.gz` (ids `VAR_`): 35 models of 16 anatomical variations (`tools/variants3d/`), drawn for this atlas on the male body: vessels, nerves, a cervical rib, a horseshoe kidney, an ileal diverticulum and five positions of the appendix. Where a usual vessel or organ is only changed in part, the rest of its mesh was kept from BodyParts3D (CC BY 4.0) or, for the obturator artery, Z-Anatomy (CC BY-SA 4.0). Course and frequency checked against standard reference textbooks. No picture or mesh of another atlas or book was copied.
- ui87: male model: the lower border of piriformis was raised by up to 1.3 cm and the sciatic nerve was led in front of the muscle and out below it (before, both overlapped). Two frequencies in the lecture on variations were made more exact.
- ui89: **Real body sections** (`data-sec/`, code `sections.js`, `tools/sections/`).
  - Photographs and CT of the Visible Human Male: courtesy of the U.S. National Library of Medicine (NLM). These adaptations may differ from the most current or accurate data available from NLM; NLM does not endorse this atlas. The ice was removed, blue areas were made dark, and the pictures were resized.
  - Aligned CT: Andreassen T.E. et al., "Three Dimensional Lower Extremity Musculoskeletal Geometry of the Visible Human Female and Male", *Scientific Data* 10, 34 (2023), University of Denver, CC BY 4.0.
  - Bone labels: Alavi S.H., Asseln M., "Visible Human Full-Skeleton 3D Bone Models" (BoneHub), doi:10.57967/hf/10464, CC BY 4.0; moved onto the photographs.
  - Liver, stomach, bowel, lung lobes, brain, spinal cord, gluteal, iliopsoas and deep back muscles: automatic outlines on the CT by TotalSegmentator (Wasserthal J. et al., *Radiology: Artificial Intelligence* 2023, Apache-2.0; ONNX form by V. Boussot, KonfAI, Apache-2.0). Edges are approximate.
  - Heart chambers, great vessels, trachea, oesophagus, kidneys, spleen, gallbladder, thyroid, bladder, prostate, rectum, anal canal, obturator internus, pancreas, duodenum: outlined for this atlas on the photographs. The end of the spinal cord and the start of the cauda equina were read from the photographs.
- ui90: **Female sections, skin maps, enlarged models**
  - `data-sec/f/`: photographs and CT of the Visible Human Female: courtesy of the U.S. National Library of Medicine; the same changes as for the male, and the same note: these adaptations may differ from the most current data available from NLM, and NLM does not endorse this atlas. Photographs 1489-1499, 1977-1979 and 2329-2331 are lost or damaged at the saw cuts and are left out. Bones: BoneHub (as above), CC BY 4.0; the forearm and hand bones were moved onto the photographs because the arms lay differently in the CT.
  - Muscles, bones and ligaments of the lower limbs in both bodies: final surface models of Andreassen T.E. et al., *Scientific Data* 10, 34 (2023), doi:10.56902/COB.vh.2022.0, University of Denver, CC BY 4.0; cut into slices and placed on the photographs. Their "peroneus longus" is one body for fibularis longus and brevis and is named so.
  - Brain parts: SynthSeg 1.0 (Billot B. et al., *Medical Image Analysis* 2023, Apache-2.0) run on the photographs. Brain stem, cerebellum, fourth ventricle and corpus callosum were outlined or completed for this atlas.
  - Female heart, great vessels, kidneys, spleen, gallbladder, uterus, vagina, bladder, urethra, rectum and anal canal: outlined for this atlas on the photographs. The ovaries could not be told apart with certainty and are not named. The end of the spinal cord (upper part of L2) was read from the photographs.
  - `data-les/skinmap-*.bin.gz` (`skinmap.js`, `tools/skinmap/`): borders written for this atlas from Moore (9th ed.), Gray's Anatomy for Students (5th ed.) and Snell (10th ed.), after the Foerster pattern; no figure was copied. Skin surfaces: BodyParts3D (CC BY 4.0) and HuBMAP Human Reference Atlas (CC BY 4.0).
  - `data-les/model-*.bin.gz` (`models3d.js`, `tools/models/`): original schematic models, computed from formulas; no outside mesh or picture was used.
  - Italian, Turkish and Vietnamese interface texts (`i18n-more.js`): written for this atlas.
- ui91: **More names on the real sections; names and texts in every language**
  - Organs, veins, diaphragm, abdominal wall, costal cartilages and discs of the male sections: Höhne K.H., Pflesser B., Pommert A., Riemer M., Schiemann T., Schubert R., Schumacher U., Tiede U. (University Medical Center Hamburg-Eppendorf), *Segmented Internal Organs of the Visible Human Male*, 2025, doi:10.5281/zenodo.15882019, CC BY 4.0; based on Höhne K.H. et al., *Methods Inf Med* 2001;40(2):83-89 and Pommert A. et al., *Med Image Anal* 2001;5(3):221-228. Changed: laid on the photographs of this atlas, resized to 1 mm, edges smoothed a little, some parts joined under one name.
  - Muscles of the arm, forearm, shoulder girdle and side of the chest in both bodies, the abdominal wall of the female, and the bones of the female wrists: outlined for this atlas on the photographs, every 10 to 30 mm, and carried between those pictures by a computer (`tools/sections/arms/`).
  - Muscles of the neck and chewing muscles in both bodies, and parts of the chest and back muscles: automatic outlines by the open models "headneck_muscles", "head_muscles" and "abdominal_muscles" of TotalSegmentator (Apache-2.0; Walter A. et al., *Cancers* 2024;16(2):415; doi:10.1101/2025.01.13.25319967), then drawn to the borders seen on the photographs.
  - `data/txt/`: names and texts of the sections, skin maps and models in 12 languages, written for this atlas (`tools/i18n/`). Italian names come from the Terminologia Anatomica 2 table of Z-Anatomy (CC BY-SA 4.0), like the Latin, French, Spanish and Portuguese ones.
  - The facts on single cells in the enlarged models were checked against Pawlina W., Ross M.H., *Histology: A Text and Atlas*, 9th ed.; Mescher A.L., *Junqueira's Basic Histology*, 17th ed.; and *Wheater's Functional Histology*, 6th ed. No text or picture was copied.
- ui93: when a section has more names than room, organs and vessels keep theirs before muscles and bones (the right ovary was losing its name).
- ui92: **Ovaries, hands and more translated names**
  - Ovaries of the female sections: found by eye on the full-resolution photographs (left 1785-1806, right 1797-1816), outlined for this atlas; the level was suggested by the ovary models of the Human Reference Atlas (HuBMAP, CC BY 4.0).
  - Muscles of the hand, pronator quadratus and the flexor tendons at the wrist: outlined for this atlas (`tools/sections/arms/mkh.py`). Bones of the hands (BoneHub, CC BY 4.0) were moved a few millimetres onto the bones seen on the photographs.
  - Names of the 3D structures in `data/txt/`: published names from Wikidata (CC0) where one exists; other names are put together from a word table written for this atlas (`tools/i18n/lex.txt`, `comp.py`).
- ui101: **Muscle attachments, second review** (20 bones, 332 areas; `tools/attach/rules.py`, `fixes.py`, `lmtest.py`)
  - Every area was measured against the named bony points of this atlas and compared again with Gray's Anatomy (42nd ed.), Moore and Snell; every muscle of the spine, ribs, hand and foot was compared with the levels and bones that the books give.
  - Moved: hamstrings on the ischial tuberosity (semimembranosus upper lateral; semitendinosus and long head of biceps upper medial; adductor magnus below), pectineus, adductor brevis, longus and magnus on the pectineal line and linea aspera, serratus anterior (a strip along the medial border, was half of the costal surface), subscapularis, pectoralis major, latissimus dorsi and teres major on the lips and floor of the intertubercular sulcus, gluteus medius (upper back and lateral facets), quadratus plantae, muscles of the nuchal lines, lateral pterygoid, hyoid muscles, platysma, nasalis and procerus.
  - Added: longus colli, missing levels of the spinous processes, ribs 1 and 3 of serratus anterior, fifth metacarpal of the fourth dorsal interosseous, second metatarsal of adductor hallucis, and distal phalanges of the long flexors and extensors. Removed: stray areas on wrong bones and the aponeurotic part of pectoralis major.
  - Size of the gluteus medius area: about 6 cm2 in cadavers (438 mm2 lateral facet, 196 mm2 upper back facet; Robertson WJ et al., Arthroscopy 2008).
  - Layer "Muscle attachments" of the 3D bodies: 16 of these areas replaced on both sides of the male body, 14 on both sides of the female body (`tools/attach/layer.py`).
- ui99: **Muscle attachments** (`attach.js`, `data-les/attach/`, tools in `tools/attach/`); this page and its data: **CC BY-SA 4.0**
  - Bones and muscles: BodyParts3D 4.0, (c) The Database Center for Life Science, CC BY 4.0; the bones were rounded by curved subdivision.
  - Areas: Z-Anatomy (https://github.com/Z-Anatomy/Models-of-human-anatomy), CC BY-SA 4.0, laid on these bones and given smooth borders. Corrected for this atlas: 33 areas whose origin and insertion were exchanged in the source, areas on the wrong side of the body or on the wrong bone (for example insertion of extensor hallucis longus, extensor carpi ulnaris, gluteus medius and minimus, latissimus dorsi and teres major, origins of the scalene muscles).
  - Missing areas (about 90) were computed from the contact of the 3D muscle with the bone, or placed by hand on the bony landmark: greater trochanter, trochanteric fossa, calcaneal tuberosity, mastoid notch, sacrum, Gerdy's tubercle, tendon of plantaris.
  - Checked against Gray's Anatomy (42nd ed.), Moore and Snell. Not painted: muscles that end only in skin, fascia or tendon sheets, extra-ocular, pharyngeal, laryngeal and intercostal muscles, and the short deep muscles of the back.
  - Layer "Muscle attachments" of the 3D body: area on the front of the ulna renamed from flexor carpi ulnaris to flexor digitorum profundus; sides of rectus capitis anterior and posterior minor corrected.
- ui97: **Real ear** (`earcut.js`, `data-les/model-earreal.bin.gz`, `data-sec/ear/`, tools in `tools/ear/`)
  - OpenEar library, specimen ZETA: Sieber D, Erfurt P, John S, et al. The OpenEar library of 3D models of the human temporal bone based on computed tomography and micro-slicing. Sci Data 2019;6:180297. Data: doi 10.5281/zenodo.1473724, CC BY 4.0.
  - Side: right. The folder of the original CT is named "DICOM_rechts" (German: right), and all registration matrices of the source have determinant +1, so nothing was mirrored.
  - Changed: turned by 25 degrees about the upright axis so that the canals stand in the planes of the body; meshes reduced; the segment "Scala Vestibuli" divided into cochlea, vestibule, three canals and common limb; the segment "Cochleovestibular nerve" is the whole meatus, so the facial, vestibulocochlear, cochlear and vestibular nerves in it were traced for this atlas on the photographs (the lower vestibular division and the fine branches are not marked); tympanic cavity, antrum and air cells taken from the photographs by colour. Slices cut again in three planes: photographs in the middle, the cone-beam CT of the same bone around them.
  - Checked (`tools/ear/check.py`): anterior canal 18.0 mm (Gray 15–20), posterior 20.6 mm (18–22), lateral 12.6 mm (12–15), common limb 3.8 mm (4), vestibule 6 x 5 x 4 mm (Moore about 5).
- ui95: **Chest X-ray** (`xray.js`, `data-les/img/cxr-pa.webp`, `cxr-lat.webp`, lecture "Radiology of the thorax")
  - Radiographs: Mikael Häggström, M.D., Wikimedia Commons, CC0 1.0 (Normal posteroanterior and lateral chest radiograph). Changed only to WebP format.
  - Points, borders and texts were placed and written for this atlas by reading the films. Not named, because they cannot be told with certainty on these films: carina and horizontal fissure.
- ui94: **Movements, library, learning path, body in cubes, seven more enlarged models, myotomes**
  - `motion.js`: joint centres, ranges and muscle roles written for this atlas (names of nerves from the muscle cards); no motion-capture data was used. The walking curves are drawn after the usual textbook pattern of hip, knee and ankle angles.
  - `models-b.js`, `tools/models/{kidney,nephron,ear,cochlea,eye,cavsin,disc}.py`: original schematic models computed from formulas; no outside mesh or picture was used. The main numbers were compared with Gray's Anatomy (42nd ed.), Moore (9th ed.), Snell (10th ed.), Junqueira (17th ed.) and Ross and Pawlina (9th ed.).
  - `data-sec/cubes/`, `cubes.js`, `tools/cubes/`: the photographs of the Visible Human Male and Female (courtesy of the U.S. National Library of Medicine) reduced to blocks of 4 mm (whole body) and 2 mm (regions), with the names of the real sections. Sources and conditions as for ui89 to ui92. These adaptations may differ from the most current data available from NLM; NLM does not endorse this atlas. Fifteen missing sections in each body were filled with their neighbour.
  - `library.js` and `path.js` only bring together data that are already in the atlas.
  - Names of the new model parts: Latin and Arabic written for this atlas; other languages from Wikidata (CC0) where one exists.
- ui100: muscle attachments, second round of corrections (`tools/attach/tune.py`): insertion of serratus anterior (costal surface along the medial border), origins of semimembranosus, long head of biceps femoris and semitendinosus on the ischial tuberosity, insertion of semispinalis capitis, origins of procerus, nasalis, hyoglossus and psoas major (T12), insertions of thyrohyoid and longissimus thoracis (lumbar). Models of the kidney and of the cochlea drawn again (`tools/models/kidney.py`, `snail.py`).
- ui100: on the website, X-ray films open in the Virtual Radiology Atlas, microscopic models in the Virtual Histology Atlas and lectures on development in the Virtual Embryology Atlas (`ext.js`).
- ui101: `tools/attach/tune.py` now corrects what the second review left: parts of subscapularis and serratus anterior on the back of the scapula (also in the layer of the two 3D bodies), longissimus thoracis on lumbar spinous processes, psoas major on T12, hyoglossus and thyrohyoid along the greater horn.
- ui102: **muscle attachments, third review** (20 bones or groups of bones, 337 areas; `tools/attach/rules.py`, `fixes.py`, `paint.py`; `tune.py` now only takes away loose pieces)
  - Compared bone by bone with the attachment plates of Netter (8th ed.), Thieme Atlas of Anatomy (2nd ed.) and A.D.A.M. Student Atlas, and with the text of Gray's Anatomy (42nd ed.), Moore and Snell. No picture was copied: the outlines were drawn on the bones of this atlas.
  - Every area was measured against the named bony points of this atlas (`lmtest.py`), and every muscle of the spine, ribs, hand and foot compared with the levels and bones that the books give (`lev.py`).
  - Changed: subscapularis, serratus anterior, supraspinatus, teres major and minor, levator scapulae, rhomboids, trapezius on the acromion, coracoid process; pectoralis major, latissimus dorsi and teres major on the intertubercular sulcus; medial head of triceps; thumb muscles and extensor indicis on the forearm; gluteal muscles, rectus femoris, hamstrings, adductors, vastus medialis (a line, no longer the medial surface of the shaft); first rib; muscles of the nuchal lines; pterygoids, temporalis, hyoid bone.
  - Added: longus colli, quadriceps on the tibial tuberosity, styloglossus, stylopharyngeus, supinator on the humerus, humeroulnar head of flexor digitorum superficialis, extensor digiti minimi, missing levels of the spinous processes.
  - Size of the gluteus medius area: about 6 cm2 in cadavers (Robertson WJ et al., Arthroscopy 2008;24:130-136).
  - Layer "Muscle attachments" of the 3D bodies: 21 of these areas replaced on both sides of the male body, 19 on both sides of the female body (`layer.py`).
- ui103: loose pieces of supraspinatus on the scapular spine and upper border removed (`tune.py`), also in the layer of the two 3D bodies; card of stylopharyngeus added.
- ui103: normals of the attachment layer of both bodies repaired (some areas looked black).
- ui104 review: points of the trochlear groove and patellar facets, nasal crest of the maxilla, pubic tubercle and crest, symphysial surface, tubercle of the iliotibial tract, deltoid tubercle, arytenoid cartilage and hyoid bone corrected on both bodies; points of T1, T8, T12, second rib and first and fifth metatarsal bones added.
- ui105: landmarks of every vertebra, rib, metacarpal, metatarsal and phalanx on both bodies (`tools/marks/rep*.py`, `put2.py`); crest of the neck of the sixth rib corrected; sites of inconstant structures; nutrient foramina placed at the usual level of the shaft (ranges in Campos FF et al., Surg Radiol Anat 1987; Kizilkanat E et al., Ann Anat 2007;189:87-95).
- ui105: new layers drawn for this atlas on the bones, tendons and vessels of the model (`tools/fine`): annular and cruciform pulleys of fingers and toes, digital sheaths of the toes, extensor expansions, intermetatarsal bursae, meniscofemoral ligaments, divisions of the internal iliac artery, sural, sphenopalatine and ethmoidal arteries with their nasal branches, mylohyoid branch, posterior vein of the left ventricle, persistent median artery. No picture or model was copied. Positions follow:
  - Pulleys of the toes: high-resolution ultrasound with dissection, Skeletal Radiol 2025 (doi 10.1007/s00256-025-04901-w); 11.7 T MRI, Skeletal Radiol 2014 (doi 10.1007/s00256-014-2019-y). The two do not agree on A4 (distal joint or middle phalanx): it is drawn on the middle phalanx up to the joint. A5 is not drawn.
  - Intermetatarsal bursae: Radiology 2001 (doi 10.1148/radiol.2212010469); J Bone Joint Surg Br 1980;62-B (doi 10.1302/0301-620X.62B2.7364832).
  - Persistent median artery: Rodríguez-Niedenführ M et al., J Anat 1999 (PMC1467965); prevalence from the meta-analysis PMID 34371525.
- ui105: the two meshes of flexor digitorum superficialis and of extensor carpi ulnaris in BodyParts3D are the heads of these muscles (checked by their contact with humerus, radius and ulna); they now carry the names of the heads.
- ui105: names of landmarks, regions and new parts in French, Spanish, Portuguese, Italian, Chinese, Japanese, Korean, Hindi and Vietnamese written for this atlas (`tools/i18n/names2.txt`, `lex2.txt`, `comp2.py`, `names3.py`). They were not read by a native anatomist of every language. German and Turkish keep the Latin term, as their textbooks do.
- ui105 review: ophthalmic artery drawn again on both bodies (below and lateral to the optic nerve in the optic canal, then over the nerve to the medial wall of the orbit, where the ethmoidal arteries leave it); anterior cruciate ligament of the male body drawn again as a straight band; meniscofemoral ligaments of the female body drawn on her own menisci, in front of and behind the posterior cruciate ligament. Points of the ischium, pubis, arytenoid and thyroid cartilages and the nutrient foramen of the fibula of the female body corrected.
- ui106: joints, sutures and sulci as named points on both bodies, computed for this atlas as the place where the two bones or gyri of the model meet (`tools/fine/jn.py`, `jn1.py`, `jn2.py`); facet joints and intervertebral foramina between two existing points; 74 more bone points placed on pictures of the bones (`jn3.py`, `put3.py`). Sites of epiphysial lines and of inconstant structures show the usual position, not a feature of these bones.
- ui106: the library also lists the skin areas of roots and nerves, the names on the drawn sections of spinal cord and brain stem and on the other drawings, and other names in common use (`altnames.js`); names of the new points in `tools/i18n/names106.py`.
- ui106 review: female points of the acetabular roof, ischiopubic junction, accessory sacro-iliac facet, laminae of S1, canal for the vertebral artery and anterior colliculus of the medial malleolus corrected; names of the new points completed in all languages.
- ui107: enlarged models of the deciduous teeth (`tools/models/milk.py`, eruption ages after the American Dental Association, FDI numbers), of the fundus of the internal acoustic meatus (`iamf.py`) and of the branches of the cavernous part of the internal carotid artery with the walls and folds of the cavernous sinus (`cavsin.py`), all shaped by formulas for this atlas; third molars, costal cartilages 8 to 10 and palpebral arteries with their arcades computed on both bodies (`tools/fine/x107.py`), six more named points on each body (`put107.py`). Forms and sizes follow standard textbooks; frequencies of the small branches after *Front Oncol.* 2021, doi 10.3389/fonc.2021.702574. These parts are drawings, not scans.
- ui107: words of microscopic anatomy in the library open the matching page of the Virtual Histology Atlas (`histowords.js`). New names in `tools/i18n/names107.py`; the texts of the new models are in English.
- ui107 review: the meniscofemoral ligaments of the female body are again those drawn on her own bones (ui105); `tools/fine/pack.py` no longer overwrites them.
- ui108: small named points on both bodies (`tools/fine/put108.py`, `put108b.py`), among them the aortic hiatus, arcuate line, grooves of the extensor tendons, bifurcation of the internal carotid artery, subcentral gyrus and midpalmar space. Points of spaces, fascia, nodes, thin nerve branches and inconstant structures show the usual site, not a structure seen in this model. Nutrient foramina: metacarpals, Patake and Mysorekar, J Anat 1977;124:299-304; phalanges, Mysorekar and Nandedkar, J Anat 1979;128:315-22; scapula, Donders et al., Surg Radiol Anat 2020;42:887-92 (doi 10.1007/s00276-020-02441-7); ilium, Southam et al., J Surg Orthop Adv 2018;27:246-50. They mark the most common site.
- ui108: in the real ear (specimen ZETA) the three bony ampullae are now parts of their own, divided where the measured width of each canal falls from about 2 mm; the oval window follows the edge of the base of the stapes; the elliptical and spherical recesses are marked by position; the superior ligament of the malleus is drawn in (`tools/ear/add108.py`).
- ui108: spinal cord drawing with the intermediomedial nucleus, lateral intermediate substance and reticular process; more names in common use in `altnames.js`; names in `tools/i18n/names108.py`.
- ui108 review: every new point was seen on both bodies and its distance to its structure measured; wrong or doubtful other names were taken out of `altnames.js`.

### Labelled dissection photographs from Wikimedia Commons (ui109)
- Files: `data-gal/img/w001.webp` to `w418.webp` (411 pictures). Author: **Anatomist90**, Wikimedia Commons, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). Each picture names its file on Commons; the full list is `tools/commons/sources.json`.
- Changes: taken in the standard size of 960 pixels and stored as WebP. The pictures, with the names and marks printed in them, are otherwise unchanged. They stay under CC BY-SA 3.0.
- Selection: 2,275 files of this author were compared; copies of the same photograph with another name highlighted, pictures without names, drawings, pictures with names in other languages and pictures with a name that looked wrong or was cut off were left out. This was done on overview sheets with the help of an AI assistant.
- The list of names beside a picture was read from it by a program and holds only terms known to this atlas, so it can be shorter than the names in the picture. Older terms are shown with today's name in the box "Current terminology".

### Photographs of specimens and bones by other authors (ui110)
- Files `data-gal/img/o01.webp` to `o62.webp`, from Wikimedia Commons. Changes: taken in the standard size of 960 pixels or less and stored as WebP. Each stays under its own licence. Titles and names were written for this atlas.

| Picture | File on Commons | Author | Licence |
|---|---|---|---|
| o01 | [Steinhardt Museum of Natural History 2025-05-31 IZE-192.jpg](https://commons.wikimedia.org/wiki/File:Steinhardt_Museum_of_Natural_History_2025-05-31_IZE-192.jpg) | MathKnight | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| o02 | [2017-04-29-IMG 6888-Skull (Cut out).jpg](https://commons.wikimedia.org/wiki/File:2017-04-29-IMG_6888-Skull_%28Cut_out%29.jpg) | Grey Geezer, edited by MagentaGreen | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| o03 | [Human Skull.jpg](https://commons.wikimedia.org/wiki/File:Human_Skull.jpg) | Sujit kumar | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| o04 | [Crane suture metopique 01 04 2012 2.jpg](https://commons.wikimedia.org/wiki/File:Crane_suture_metopique_01_04_2012_2.jpg) | Vassil | [CC0](https://creativecommons.org/publicdomain/zero/1.0/) |
| o05 | [Skullfront.png](https://commons.wikimedia.org/wiki/File:Skullfront.png) | Xerto | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) |
| o06 | [Human Skull Anatomy.jpg](https://commons.wikimedia.org/wiki/File:Human_Skull_Anatomy.jpg) | Lokeshmanikanta 22 | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| o07 | [Female(R),Male(L) Cranium,Inf. norm.JPG](https://commons.wikimedia.org/wiki/File:Female%28R%29%2CMale%28L%29_Cranium%2CInf._norm.JPG) | Realmastery | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| o08 | [Skull inner surface.jpg](https://commons.wikimedia.org/wiki/File:Skull_inner_surface.jpg) | Matthew S. Cain (Mattcain) | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) |
| o09 | [0.4.MHNT.ANT.1996.04 Crane Humaine éclaté à la Beauchêne.jpg](https://commons.wikimedia.org/wiki/File:0.4.MHNT.ANT.1996.04_Crane_Humaine_%C3%A9clat%C3%A9_%C3%A0_la_Beauch%C3%AAne.jpg) | Didier Descouens | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| o10 | [3381250812 75bb40a1d3 oCraneEclaté.jpg](https://commons.wikimedia.org/wiki/File:3381250812_75bb40a1d3_oCraneEclat%C3%A9.jpg) | Otis Historical Archives, National Museum of Health and Medicine | [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/) |
| o11 | [Cranium - mandibula (cropped).jpg](https://commons.wikimedia.org/wiki/File:Cranium_-_mandibula_%28cropped%29.jpg) | MAKY.OREL | [CC0](https://creativecommons.org/publicdomain/zero/1.0/) |
| o12 | [Humanbraaiin.jpg](https://commons.wikimedia.org/wiki/File:Humanbraaiin.jpg) | Miserlou | Public domain |
| o13 | [Rechterhelft Brein.jpg](https://commons.wikimedia.org/wiki/File:Rechterhelft_Brein.jpg) | Leo 0607 51 | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| o14 | [Brain autopsy bottom view.jpg](https://commons.wikimedia.org/wiki/File:Brain_autopsy_bottom_view.jpg) | Jensflorian | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| o15 | [Human brain arachnoid.JPG](https://commons.wikimedia.org/wiki/File:Human_brain_arachnoid.JPG) | John A. Beal, PhD, LSU Health Sciences Center Shreveport | [CC BY 2.5](https://creativecommons.org/licenses/by/2.5/) |
| o16 | [Human brain frontal (coronal) section.JPG](https://commons.wikimedia.org/wiki/File:Human_brain_frontal_%28coronal%29_section.JPG) | John A. Beal, PhD, LSU Health Sciences Center Shreveport | [CC BY 2.5](https://creativecommons.org/licenses/by/2.5/) |
| o17 | [Human brain left dissected midsagittal view description 2.JPG](https://commons.wikimedia.org/wiki/File:Human_brain_left_dissected_midsagittal_view_description_2.JPG) | John A. Beal, PhD, LSU Health Sciences Center Shreveport | [CC BY 2.5](https://creativecommons.org/licenses/by/2.5/) |
| o18 | [Human cerebrum lateral view, a part of temporal lobe resected description.JPG](https://commons.wikimedia.org/wiki/File:Human_cerebrum_lateral_view%2C_a_part_of_temporal_lobe_resected_description.JPG) | John A. Beal, PhD, LSU Health Sciences Center Shreveport | [CC BY 2.5](https://creativecommons.org/licenses/by/2.5/) |
| o19 | [Human brain section.jpg](https://commons.wikimedia.org/wiki/File:Human_brain_section.jpg) | Bozonhiggsa | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| o20 | [Human Brain Dissected.jpg](https://commons.wikimedia.org/wiki/File:Human_Brain_Dissected.jpg) | Hikmet Gümüş | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) |
| o21 | [Human brain preserved in formaldehyde.jpg](https://commons.wikimedia.org/wiki/File:Human_brain_preserved_in_formaldehyde.jpg) | Maksym Kozlenko | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| o22 | [Human.Brain.jpg](https://commons.wikimedia.org/wiki/File:Human.Brain.jpg) | Arina.Kotova | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| o23 | [Cross-section of brain prepared by William Macewen, c.1900, Hunterian Museum.jpg](https://commons.wikimedia.org/wiki/File:Cross-section_of_brain_prepared_by_William_Macewen%2C_c.1900%2C_Hunterian_Museum.jpg) | Stephencdickson | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| o24 | [Human brain and spinal cord.jpg](https://commons.wikimedia.org/wiki/File:Human_brain_and_spinal_cord.jpg) | Z22 | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| o25 | [Human spinal cord anterior view.jpg](https://commons.wikimedia.org/wiki/File:Human_spinal_cord_anterior_view.jpg) | John A. Beal, PhD, LSU Health Sciences Center Shreveport | [CC BY 2.5](https://creativecommons.org/licenses/by/2.5/) |
| o26 | [Rückenmark - 4738.jpg](https://commons.wikimedia.org/wiki/File:R%C3%BCckenmark_-_4738.jpg) | Amada44 | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) |
| o27 | [Atlante (C1).JPG](https://commons.wikimedia.org/wiki/File:Atlante_%28C1%29.JPG) | Gliu. | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) |
| o28 | [Atlante (C1) inf.JPG](https://commons.wikimedia.org/wiki/File:Atlante_%28C1%29_inf.JPG) | Gliu | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) |
| o29 | [Epistrofeo front.JPG](https://commons.wikimedia.org/wiki/File:Epistrofeo_front.JPG) | Gliu | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) |
| o30 | [Epistrofeo.JPG](https://commons.wikimedia.org/wiki/File:Epistrofeo.JPG) | Gliu | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) |
| o31 | [Cervical vertebrae.jpg](https://commons.wikimedia.org/wiki/File:Cervical_vertebrae.jpg) | علاء | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) |
| o32 | [Thoracic vertebrae2.jpg](https://commons.wikimedia.org/wiki/File:Thoracic_vertebrae2.jpg) | علاء | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) |
| o33 | [Lumbar vertebrae2.jpg](https://commons.wikimedia.org/wiki/File:Lumbar_vertebrae2.jpg) | علاء | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) |
| o34 | [Lungs cast preparation.jpg](https://commons.wikimedia.org/wiki/File:Lungs_cast_preparation.jpg) | Tiia Monto | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) |
| o35 | [Homo sapiens skeleton.jpg](https://commons.wikimedia.org/wiki/File:Homo_sapiens_skeleton.jpg) | Tiia Monto | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) |
| o36 | [Human-Skeleton.jpg](https://commons.wikimedia.org/wiki/File:Human-Skeleton.jpg) | Sklmsta | [CC0](https://creativecommons.org/publicdomain/zero/1.0/) |
| o37 | [Skeletons in Buffalo Museum of Science - IMG 3851.JPG](https://commons.wikimedia.org/wiki/File:Skeletons_in_Buffalo_Museum_of_Science_-_IMG_3851.JPG) | Daderot | Public domain |
| o38 | [An open stomach.jpg](https://commons.wikimedia.org/wiki/File:An_open_stomach.jpg) | Israel Collado | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) |
| o39 | [Human kidneys.jpg](https://commons.wikimedia.org/wiki/File:Human_kidneys.jpg) | علاء | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) |
| o40 | [Human coccyx - 4691.jpg](https://commons.wikimedia.org/wiki/File:Human_coccyx_-_4691.jpg) | Amada44 | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) |
| o41 | [Anatomy of the Bone 279.jpg](https://commons.wikimedia.org/wiki/File:Anatomy_of_the_Bone_279.jpg) | Wasiul Bahar | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| o42 | [Anatomy of the Bone 283.jpg](https://commons.wikimedia.org/wiki/File:Anatomy_of_the_Bone_283.jpg) | Wasiul Bahar | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| o43 | [Anatomy of the Bone 284.jpg](https://commons.wikimedia.org/wiki/File:Anatomy_of_the_Bone_284.jpg) | Wasiul Bahar | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| o44 | [Sagittal section of a uterus - 1.jpg](https://commons.wikimedia.org/wiki/File:Sagittal_section_of_a_uterus_-_1.jpg) | Emőke Dénes | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| o45 | [Longitudinal section of a uterus - 1.jpg](https://commons.wikimedia.org/wiki/File:Longitudinal_section_of_a_uterus_-_1.jpg) | Emőke Dénes | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| o46 | [Longitudinal section of a uterine neck - 1.jpg](https://commons.wikimedia.org/wiki/File:Longitudinal_section_of_a_uterine_neck_-_1.jpg) | Emőke Dénes | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| o47 | [Human placenta 002.jpeg](https://commons.wikimedia.org/wiki/File:Human_placenta_002.jpeg) | lunar caustic | [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/) |
| o48 | [Plazenta Plastination.jpg](https://commons.wikimedia.org/wiki/File:Plazenta_Plastination.jpg) | Reckmann | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) |
| o49 | [Anatomy of the Bone 290.jpg](https://commons.wikimedia.org/wiki/File:Anatomy_of_the_Bone_290.jpg) | Wasiul Bahar | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| o50 | [Anatomy of the Bone 286.jpg](https://commons.wikimedia.org/wiki/File:Anatomy_of_the_Bone_286.jpg) | Wasiul Bahar | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| o51 | [Anatomy of the Bone 288.jpg](https://commons.wikimedia.org/wiki/File:Anatomy_of_the_Bone_288.jpg) | Wasiul Bahar | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| o52 | [Anatomy of the Bone 298.jpg](https://commons.wikimedia.org/wiki/File:Anatomy_of_the_Bone_298.jpg) | Wasiul Bahar | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| o53 | [Anatomy of the Bone 291.jpg](https://commons.wikimedia.org/wiki/File:Anatomy_of_the_Bone_291.jpg) | Wasiul Bahar | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| o54 | [Anatomy of the Bone 294.jpg](https://commons.wikimedia.org/wiki/File:Anatomy_of_the_Bone_294.jpg) | Wasiul Bahar | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| o55 | [Anatomy of the Bone 293.jpg](https://commons.wikimedia.org/wiki/File:Anatomy_of_the_Bone_293.jpg) | Wasiul Bahar | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| o56 | [Anatomy of the Bone 301.jpg](https://commons.wikimedia.org/wiki/File:Anatomy_of_the_Bone_301.jpg) | Wasiul Bahar | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| o57 | [Anatomy of the Bone 308.jpg](https://commons.wikimedia.org/wiki/File:Anatomy_of_the_Bone_308.jpg) | Wasiul Bahar | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| o58 | [Anatomy of the Bone 305.jpg](https://commons.wikimedia.org/wiki/File:Anatomy_of_the_Bone_305.jpg) | Wasiul Bahar | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| o59 | [Anatomy of the Bone 303.jpg](https://commons.wikimedia.org/wiki/File:Anatomy_of_the_Bone_303.jpg) | Wasiul Bahar | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| o60 | [Anatomy of the Bone 306.jpg](https://commons.wikimedia.org/wiki/File:Anatomy_of_the_Bone_306.jpg) | Wasiul Bahar | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| o61 | [Human hip bone texture.jpg](https://commons.wikimedia.org/wiki/File:Human_hip_bone_texture.jpg) | Patrick Siemer | [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/) |
| o62 | [Em - Homo sapiens - 40.jpg](https://commons.wikimedia.org/wiki/File:Em_-_Homo_sapiens_-_40.jpg) | Emőke Dénes | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |

### Bones photographed by Wasiul Bahar (ui111)
- Files `data-gal/img/o63.webp` to `o667.webp`: 604 photographs of human bones by [Wasiul Bahar](https://commons.wikimedia.org/wiki/User:Wasiul_Bahar) (o134 is not used; o41 to o43 and o49 to o60 are 15 earlier photographs by the same author) from Wikimedia Commons (project Korikath), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: taken in the standard size of 960 pixels and stored as WebP; they stay under CC BY-SA 4.0. The file on Commons is linked under each photograph; the list is in `tools/commons/sources_bones.json`. Titles and names were written for this atlas with the help of an AI assistant; side and aspect are only given where the author names them or the picture shows them clearly.

### CT and MRI pictures of questions and stations (ui110)
- `data-qbank/img/ct_*.webp`, `mr_*.webp`: single slices of the data sets used in the [Virtual Radiology Atlas](https://hesham977.github.io/Virtual-Radiology-Atlas/), cut to size, with one structure outlined in orange and side letters added. Script: `tools/qbank/rad/`.
- `ct_*`: *TotalSegmentator CT dataset* v3.0.0, Wasserthal J, et al., University Hospital Basel, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), https://doi.org/10.1148/ryai.230024
- `mr_hvsmr27`: HVSMR-2.0, Pace DF, et al. 2024, https://doi.org/10.1038/s41597-024-03469-9, CC BY 4.0
- `mr_spd190`: SPIDER, van der Graaf JW, et al. 2024, https://doi.org/10.1038/s41597-024-03090-w, CC BY 4.0
- `mr_t17t`: Lüsebrink F, et al. 2021, https://doi.org/10.1038/s41597-021-00923-w, CC0
- `mr_knsag`, `mr_kncor`: Open Knee, generation 1, Erdemir A, Sibole S, et al., Cleveland Clinic, https://simtk.org/projects/openknee, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/); these pictures stay under CC BY-SA 3.0.

### Enlarged regional models and circulation (ui109)
- `data-les/model-*.bin.gz` for shoulder, elbow, wrist, hip, knee, ankle, tmj, brplex, lsplex, heart, larynx, brtree, livseg, pancr, willis, basal, orbit, testis, femorg, pharynx, cnbase and (ui119) axilla, cubital, finger, femtri, poplit, gluteal, sole, inguinal, mpelvis, pelfloor, coeliac, colon, biliary, retrop, diaph, chestwall, mediast, thyroid, nose, mastic and (ui119) palm, forant, forpost, armreg, thighpost, legant, legpost, face, necktri, subocc, lumbar, backm, scj, pelvlig, abdwall, tongue and lymph: parts of the male and female bodies of this atlas, cut, reduced and enlarged. They keep the licences of their sources above: BodyParts3D (CC BY 4.0), Z-Anatomy (CC BY-SA 4.0), Human Reference Atlas (CC BY 4.0) and shapes drawn for this atlas. A model that holds parts of Z-Anatomy is under CC BY-SA 4.0 as a whole. Scripts: `tools/models/regional/`.
- `data-les/model-breast.bin.gz`, `model-placent.bin.gz`, `model-mouth.bin.gz` (ui119): reference organs of the Human Reference Atlas 3D Reference Object Library, on NIH 3D: Breast (mammary gland), Female left, Heidi Schlehlein 2022, https://doi.org/10.48539/HBM378.VWZG.633 (https://3d.nih.gov/entries/3DPX-020977); Placenta, Full Term, Female, Heidi Schlehlein 2022, https://doi.org/10.48539/HBM796.CQJZ.982 (https://3d.nih.gov/entries/3DPX-020985); Mouth, Female (https://3d.nih.gov/entries/3DPX-022826). [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); simplified, grouped and recoloured.
- `data-les/model-flow.bin.gz`, `model-flow-d.bin.gz`: heart, arteries and veins of BodyParts3D (CC BY 4.0), reduced, with the way along the vessels computed for this atlas.

### Questions, cases, stations and objectives (ui109)
- `data-qbank/`, `data-les/objectives.json`: written for this atlas with the help of an AI assistant; no text of a book, course or other atlas was copied.
- `data-qbank/img/*.webp`: pictures of the enlarged models with one part in orange (licence as for the models).
- ui109 review: the questions, cases, objectives and model texts were read again; seven photographs with a wrong or unclear label were left out.
- ui110: `data-les/bk.json` (lectures of the back and vertebral column), 35 questions and 35 stations on CT and MRI pictures, and the titles of the photographs `o01` to `o62` were written for this atlas with the help of an AI assistant.
- ui111: `embwords.js` (links to the Embryology Atlas) uses the list of structures of the author's own Virtual Embryology Atlas.
- ui113: `tissuewords.js` (which page of the Histology Atlas belongs to a structure) and `data-les/go.json` (links in the card of a structure, written by `tools/golinks.py`) were written for this atlas with the help of an AI assistant.
- ui114: the Arabic names of 1,585 structures (`tools/i18n/fix.json`) were written for this atlas with the help of an AI assistant.
- ui115: the Arabic words of the detailed brain and reproductive views (names, buttons, notes, pathway cards) were written for this atlas with the help of an AI assistant.
- ui119: the Arabic origin, insertion, nerve and action of the muscles were written for this atlas with the help of an AI assistant.
- ui120: **detailed models and pathway diagrams**
  - `model-cbhd` and `model-cbsec`: made from the surface of a human cerebellum published by Sereno M.I., Diedrichsen J., Tachrount M., Testa-Silva G., d'Arceuil H., De Zeeuw C. (2020), *The human cerebellum has almost 80% of the surface area of the neocortex*, PNAS 117:19538–19543, data at https://mri.sdsu.edu/sereno/cereb, CC BY 4.0. Changes: filled, smoothed, simplified, cut and coloured. The lobules were fitted from the probabilistic atlas of Diedrichsen J. and others (2009), NeuroImage 46:39–46, https://github.com/DiedrichsenLab/cerebellar_atlases, CC BY.
  - `model-sthd`, `vulhd`, `femhd`, `hymen`, `hymrep`, `clit`, `fgm`, `uano`, `gano`, `vano` and `tractmap.js`: original shapes, drawings and texts written for this atlas with the help of an AI assistant (`tools/models/hd/`). No picture of another work was copied. The types of female genital mutilation follow the World Health Organization; the anomalies of the uterus follow the ASRM classification of 2021.

## Check against the indexes of the textbooks (ui119)

- The lectures were compared with the indexes of the standard reference textbooks. Thirteen topics were added (fractures of the face, cardiac cycle, imaging and surgery of the breast, fractures of the hand, painful shoulder and elbow, injuries of the thigh and leg, deformities of the foot, blocked arteries, gait, healing of bone, and the lecture *Skin and fascia*). Texts and tables: original.
- ui125: **Muscle attachments, long muscles of the neck and back** (`tools/attach/add.py`); levels compared with Gray's Anatomy (42nd ed., ch. 46), no text or figure copied
  - Added: semispinalis cervicis on the transverse processes of T1 to T6, longissimus capitis on C4 to C7 and T1 to T5, longissimus cervicis on T1 to T5 and C2 to C6.
  - Moved: iliocostalis cervicis on C5 and C6 from the articular process to the posterior tubercle.
  - Position and size of these small areas are schematic.
- ui130: **Openings of the skull, venous sinuses of the dura**
  - `data-les/model-skfor.bin.gz`, `data-les/model-dursin.bin.gz` (`tools/models/hd/skull/`): skull of BodyParts3D, (c) The Database Center for Life Science, CC BY 4.0, joined to one piece, smoothed, cut and its openings opened at their places. Nerves, vessels and sinuses: drawn for this atlas. Falx and tentorium: shapes of this atlas. Pictures of other works were looked at for the choice of view only; no picture was copied. Both models: CC BY 4.0. Texts compared with Gray's Anatomy (42nd ed.), Moore (9th ed.) and Snell (Clinical Neuroanatomy); thickness is schematic, and the smaller sinuses vary.
  - Foramen ovale and foramen magnum: their points moved from the edge to the middle of the opening.
  - The MRI sections of the brain (ui128) moved to the Virtual Radiology Atlas; old links lead there. The older cerebellum model `cbhd` is no longer in the list; its link opens `cbreal`.
- ui129: **Start page by regions, new brain stem, faster opening**
  - `home.js`: the start page with eight regions; each has its bones, muscles, organs, enlarged models, lectures, questions and cases in one place. The eight pictures (`data-les/img/rg_*.webp`) are views of this atlas, made from the models listed above (BodyParts3D CC BY 4.0, Z-Anatomy CC BY-SA 4.0, HRA CC BY 4.0, Allen CC BY 4.0 where shown); they are shared under CC BY-SA 4.0.
  - `data-les/model-stnew.bin.gz`: brain stem drawn for this atlas (`tools/models/hd/stem2`), a schematic model with natural colours, relief of the fibres and bundled nerve roots. The earlier model `sthd` stays.
  - The bones load first and the other systems after them; the modules are announced to the browser in advance.
  - Split: the bar moves only when its knob is taken, and a button puts the parts back, in full screen too.
- ui128: **Real brain, real cerebellum, bones in natural light, menus**
  - `data-les/real/*.webp` (`neuroreal.js`, `tools/realbrain/`): sections of one human brain, 7 tesla MRI after death, 0.1 mm, volume in MNI space. Edlow BL, Mareyam A, Horn A and others. 7 Tesla MRI of the ex vivo human brain at 100 micron resolution. Scientific Data 2019;6:244. Data: OpenNeuro ds002179, CC0 1.0. Names placed for this atlas.
  - `data-les/model-cbreal.bin.gz` (`tools/models/hd/cerebellum2/`): surface of a whole human cerebellum, 9.4 tesla, 0.19 mm. Sereno MI and others, PNAS 2020;117:19538, CC BY 4.0; vermis outlines by the same authors (data update, December 2024). Lobules: Diedrichsen and others 2009, CC BY; the borders were moved to the nearest real fissure for this atlas. The older model `cbhd` stays in the list.
  - Bones (`data-les/plates`, `data-les/attach`): shapes unchanged; the light that reaches every point was computed (`tools/attach/light.py`) and is stored behind the triangles; pores and grain are drawn by the graphics card (`attach.js`).
- ui127: **Carpal and tarsal bones** (`tools/models/smallbones/`, `data-les/model-carpm`, `model-carpl`, `model-tarsm`, `model-tarsl`)
  - Bones: BodyParts3D 4.0, (c) The Database Center for Life Science, CC BY 4.0. Muscle areas: Z-Anatomy, CC BY-SA 4.0, corrected and completed as described under ui99 to ui125; the two models with muscles are CC BY-SA 4.0.
  - Ligaments and joint surfaces: drawn or computed for this atlas on these bones; width, thickness and borders are schematic. No figure was copied. Facts compared with Gray's Anatomy (42nd ed., ch. 50, 51, 78, 79) and Moore (9th ed.).
  - Muscle attachments: deep head of flexor pollicis brevis added on the trapezoid and capitate.
- ui125: **Joints and ligaments of the vertebrae; typical and atypical vertebrae** (`tools/models/vertebrae/`, `data-les/model-cvj`, `model-vlig`, `model-vtype`)
  - Bones, discs and vertebral arteries: BodyParts3D 4.0, (c) The Database Center for Life Science, CC BY 4.0, in the smooth form of the attachment pages (CC BY-SA 4.0).
  - Ligaments, membranes, joint capsules and articular facets: drawn for this atlas from points on these bones; thickness and borders are schematic. No figure was copied.
  - Facts and the classification (typical C3-C6, T2-T8, L1-L4) compared with Gray's Anatomy (42nd ed., ch. 46), Moore (9th ed.) and Snell (10th ed.). Moore counts C3-C7 as typical; T9 is atypical when the tenth rib does not reach it.
  - Names and texts of the three models in 13 languages: written for this atlas, not yet read by a native-speaking doctor.
- ui124: **Muscle attachments, third review, bone by bone** (`tools/attach/add.py`)
  - The muscles on each bone shown alone were compared again with Gray's Anatomy (42nd ed.; muscles of the neck, back, thorax, abdomen, leg, foot and jaw) and Moore (9th ed.). Books were used for checking only; no text or figure was copied.
  - Added, 32 areas that were missing on one bone: extensor digitorum longus on the lateral condyle of the tibia; tibialis posterior on the sustentaculum tali, cuboid, intermediate cuneiform and third and fourth metatarsals; extensor digitorum longus and brevis on the middle phalanges of the third and fourth toes (the brevis reaches the bone through the tendons of the longus); flexor carpi radialis on the third metacarpal; iliacus on the lateral part of the sacrum; superficial head of medial pterygoid on the maxilla and palatine bone; scalene muscles, longus capitis and splenius cervicis on C2 to C5; iliocostalis thoracis on C7 and ribs 8, 11 and 12; splenius capitis on T3; diaphragm on rib 8; iliocostalis cervicis on ribs 3 to 6; levatores costarum on ribs 1, 2 and 12.
  - Corrected: transversus abdominis taken off the bony ribs 8 to 10 (it belongs to the costal cartilages, shown with the seventh rib); diaphragm on ribs 9 and 10 limited to the front end of the rib.
  - Position and size of the added areas are schematic: carried over from the neighbouring bone or set on the named place.
- ui122: Body guide (`bodymap.js`, `bodytext.js`, `tools/bodyguide/`). The body is the same as in the rest of the atlas (Z-Anatomy and BodyParts3D, CC BY-SA; the other sources are listed above). The texts on pain, referred pain, red flags, muscles and organs were written for this atlas with the help of an AI assistant; nothing was copied from another site. For learning, not for diagnosis.

### X-ray, CT and MRI (ui131)
- The CT of the Visible Human, the questions of radiological anatomy, the CT and MRI stations and the 64 radiographs of the Bassett Collection are shown in the [Virtual Radiology Atlas](https://hesham977.github.io/Virtual-Radiology-Atlas/#body) and no longer in this atlas. This atlas shows the photographs of the same sections. Their files were removed from this repository on 31 December 2026; notes above about `data-qbank/img/ct_*`, `mr_*`, `data-les/real/` and the CT of the body sections describe the files now kept there.

### Real bones scanned in 3D (ui132)
Files `data-les/plates/*_r.bin.gz`. Models by **Eric Bauer**, Elon University (https://sketchfab.com/ebauer4), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: reduced to 160,000 triangles, turned to the anatomical position, true size and side kept, shading added. The side of the body was found by comparing each bone with the bones of this atlas. The named points were carried over from the bones of this atlas (partly Z-Anatomy, CC BY-SA 4.0) and checked on pictures; so the page is under CC BY-SA 4.0. Scripts: `tools/models/realbones/`.

- Left femur: [femur_r](https://sketchfab.com/3d-models/human-femur-a9c1f1a88b104c3fbfe975fa10b31b31)
- Left tibia: [tibia_r](https://sketchfab.com/3d-models/human-tibia-7c1979d6127749bc80a9d9276d24edcd)
- Left fibula: [fibula_r](https://sketchfab.com/3d-models/human-fibula-5f239617db8d4d2eaaf13b8616acf70e)
- Left hip bone: [hip_r](https://sketchfab.com/3d-models/human-pelvic-bone-71a2dfe1a80444f89d90212a921ed0a2)
- Left scapula: [scapula_r](https://sketchfab.com/3d-models/human-scapula-0745bbb368b4401db89e73babe440ee8)
- Left clavicle: [clavicle_r](https://sketchfab.com/3d-models/human-clavicle-fd3ae947be90403d9a79d8e9669af236)
- Left radius: [radius_r](https://sketchfab.com/3d-models/human-radius-5859fa73306d45fe96049d60468ec996)
- Left humerus: [humerus_r](https://sketchfab.com/3d-models/human-humerus-367fade2e5cb45fea2502faddff64f5f)
- Right ulna: [ulna_r](https://sketchfab.com/3d-models/human-ulna-cd6a2f43969f4153ad395442daa86503)
- Atlas: [atlas_r](https://sketchfab.com/3d-models/human-atlas-c1-vertebra-03657338956d41158be94cf19b150402)
- Axis: [axis_r](https://sketchfab.com/3d-models/human-axis-c2-vertebra-34eda94dbc264baab7757eb34e1f9b04)
- Cervical vertebra C3 or C4: [c4_r](https://sketchfab.com/3d-models/human-cervical-vertebra-c3-or-c4-29b6bb536df84df08fa0ad444c3b01d1)
- Thoracic vertebra T5 or T6: [t5_r](https://sketchfab.com/3d-models/human-thoracic-vertebra-t5-or-t6-abd1b3a2116a449f94bccb86d1e17f54)
- Sacrum and coccyx: [sacrum_r](https://sketchfab.com/3d-models/human-sacrum-49aafdac520046ab97afc33a26d47d0c)

### Female pelvis and genital organs (ui132)
- `data-les/model-fpelv.bin.gz`, `data-les/tex/fp-*.webp`: "Female Reproductive System" by the Stanford EdTech team (https://sketchfab.com/stanfordedtechteam), https://sketchfab.com/3d-models/female-reproductive-system-c4d5e725198d4a1997c641d548bb20ce, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- `data-les/model-vsec.bin.gz`, `data-les/tex/vs-*.webp`: "Female Reproductive Organs-X Section" (https://sketchfab.com/3d-models/female-reproductive-organs-x-section-6c89dc45574c40b3981e8de6310d28d4) and "Female Reproductive Organs- Whole" (https://sketchfab.com/3d-models/female-reproductive-organs-whole-a7638a209026490fa3c8a3f9eecafcf9) by Catherine Vallance, CC BY 4.0.
- `data-les/model-furin.bin.gz`, `data-les/tex/fu-*.webp`: "Female Reproductive and Urinary Systems" by Catherine Vallance, https://sketchfab.com/3d-models/female-reproductive-and-urinary-systems-0ba41334eb384f5b999d7469f906d3ae, CC BY 4.0. The transparent skin is left out.
- Changes to all three: cut into named parts, pictures reduced, shading, names and texts added. Scripts: `tools/models/female/`.

### The body apart (ui136)
`apart.js` shows the models already listed in this file in new arrangements; no model was added. The idea of separated systems and pieces moved by hand was seen in Anatomy Studio (https://github.com/anaba5is/anatomy-studio, MIT). The code and the design here were written for this atlas; no code, text or picture was copied.

### Offline Windows app, version 1.3.0
- Shoulder (88-2) and ankle mortise (178-5): two radiographs of the Bassett Collection, Lane Medical Library, Stanford University, CC BY-SA 4.0, cut from the picture of the Radiology atlas, reduced in size; names and lines added. They are shown in the lectures "Joints of the upper limb" and "Joints of the lower limb" of the app. The other photographs of the collection and the real body sections are not part of it.
