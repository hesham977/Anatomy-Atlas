# Attribution

## Copyright of this atlas
&copy; 2026 Prof. Hesham N. Mustafa. This covers the interface, the software, the packaging and organisation of the data,
and the adapted female bone, cartilage and muscle models (`data-female/skeletal_h`, `connective_h`, `muscular_h`).
It does not cover the underlying anatomical data, which remain the property of their owners under the licences below
(BodyParts3D 4.0 and the Human Reference Atlas: CC BY 4.0; the six BodyParts3D 3.0 lung and liver meshes: CC BY-SA 2.1 Japan, see below).
Geometry packaged from other open-source work keeps its own licence as stated in this file.

## Anatomy data
**BodyParts3D**, © The Database Center for Life Science, licensed under
[Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/).

- License page: https://dbarchive.biosciencedbc.jp/en/bodyparts3d/lic.html
- Dataset: https://dbarchive.biosciencedbc.jp/en/bodyparts3d/download.html (release 4.0)
- Reference: Mitsuhashi N, et al. BodyParts3D: 3D structure database for anatomical concepts. *Nucleic Acids Res.* 2009. https://doi.org/10.1093/nar/gkn613

BodyParts3D is an adult male reference anatomy. It does not represent every structure or every anatomical variant. It supplies the **Male** body of this atlas.

## Adaptations
The geometry in `data/` was taken from the simplified, browser-ready conversion of BodyParts3D 4.0 published in the
open-source project [ashemag/human-atlas](https://github.com/ashemag/human-atlas) (MIT licence; geometry simplified with
meshoptimizer, 0.2 % relative error per structure, axes converted to metres / Y-up). Here it was only repacked into one
gzip file per body system (`data/*.bin.gz`) with a compact manifest (`data/manifest.json`) so that systems load on demand.
Part names are the FMA/BodyParts3D English names; the "Also called" line (e.g. Fibularis = Peroneus) is added by this viewer.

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
- Dataset DOI: https://doi.org/10.48539/HBM637.DWBM.744
- Creators listed on the HRA page: Kristen Browne and Heidi Schlehlein; project lead Katy Boerner; internal reviewers Bruce W. Herr II and Ellen M. Quardokus; publisher HuBMAP, funded by the U.S. National Institutes of Health (OT2OD033756, OT2OD026671).
- Library: https://humanatlas.io/3d-reference-library (organ entries are also listed on https://3d.nih.gov/collections/40)
- The organs were built from the Visible Human Dataset of the U.S. National Library of Medicine (Spitzer V, Whitlock DG, 2002); the brain structures come from the Allen brain reference atlas (Ding SL, et al. 2016) and were mirrored and resized to fit the body.
- Adaptations here: the GLB was converted directly (node transforms applied, metres, Y-up, feet on the floor, coincident vertices welded and normals averaged), regrouped into body-system files, and large meshes reduced with meshoptimizer (skin 150,000 triangles, vessels 100,000, oral-cavity and fat meshes 40,000, everything else 50,000; structures below these limits are untouched, including all brain structures). Two landmark points were removed, unnamed parts (named "-" in the source) were named from their identifiers, and the label corrections below were made.
- **Kept from version 1.5:** version 1.10 contains only the ilium in the hip bone, so the eight pubis and ischium meshes (compact and trabecular bone, left and right) of version 1.5 (DOI https://doi.org/10.48539/HBM352.BTSQ.586) were kept to keep the hip bone complete. They are lower-resolution than the version 1.10 ilium (1,300 to 2,900 triangles each); positions agree with the version 1.10 ilium to within a millimetre or two.
- **Scope: partial.** Included: vertebral column (atlas to the sixth lumbar vertebra named in the source, with 48 disc and nucleus pulposus meshes), sternum and manubrium, sacrum, coccyx, hip bone, femur, tibia, fibula and patella with knee ligaments, 16 muscles (eye muscles and rectus femoris with its tendon); pelvic organs (uterus, ovaries, tubes, vagina), digestive tract with the oral cavity (teeth, gums, tongue, palate, salivary glands), urinary, respiratory, cardiac, vascular, lymphatic and sensory structures, the Allen brain parcellation, spinal cord, skin and breast. There is no skull, no rib cage and almost no muscle: for those use the Male body.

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
The female parts labelled "adapted from male" (the "Bones", "Muscles" and "Cartilage & ligaments" layers each combine them with the HRA parts in one row; hover a row to see the split) (`data-female/skeletal_h.bin.gz`, `data-female/muscular_h.bin.gz`, `data-female/connective_h.bin.gz`; manifest ids starting with `H_`) are **not** Human Reference Atlas data. They are the BodyParts3D 4.0 male skull, mandible, teeth, ribs, costal cartilages, clavicles, scapulae, arm, hand and foot bones, 391 male muscles (the 16 HRA female muscles are kept; the male eye muscles, the quadriceps duplicates, the cardiac papillary muscles and the three intercostal-muscle meshes are left out, because the warp tore the intercostals into ragged sheets) and the male cartilage and ligament structures that the female set lacks, moved onto the female body.
- Method: a thin-plate-spline warp fitted on paired landmarks (vertebra centres C1 to L5, sacrum, manubrium, lower sternum, femur, tibia and patella ends, iliac crest and wing, eyeball centres, and four lower-pelvis points per side: ischial tuberosity, front of the pubis, anterior and posterior superior iliac spines), with extra pinning points (a centre point and two rings around each femur and tibia axis) so that the legs and feet translate rigidly instead of stretching. Each arm is fitted in three segments (upper arm, forearm, hand) joined at the elbow and wrist: rotation and scale about each joint were fitted so that the male skin of the segment lies on the female skin (median skin distance 10 mm for the upper arm, 5 mm for the forearm, 9 mm for the hand).
- Limits: the shapes remain male shapes. Fine sex differences (mandibular angle, skull size and brow, rib-cage proportions, scapula and humerus size) are not represented, and the placement of the arm and hand bones is approximate (about 1 to 4 cm from the skin axis at some points). Please do not use these layers for measurements.
- Muscles: placed by the same warp, then pushed inward with a smooth, shared displacement field wherever they poke through the female skin (limit 3 mm inside the skin). After this, 0 of the 333 muscles other than the small hand and foot muscles have more than 20% of their vertices outside the skin; about 110 vertices of roughly 466,000 remain more than 3 mm outside (largest about 1 cm). The small hand and foot muscles are not constrained, because the female hand skin is mitten-shaped and the foot skin is flat, so they partly lie outside it. Thigh muscles are moved rigidly with the femur axis (blended into the pelvis warp above the groin), and the feet are yawed about the ankle to match the less toed-out female foot skin. Known visible flaws: the hand bones are the male hand bones, scaled and carried with the forearm so the wrist stays straight, which leaves the finger bones slightly shorter than and medial to the female hand skin. The finger-like slips of the serratus anterior along the chest wall are real digitations present in the male source model too, not a fitting error. Muscle bellies are male shapes: the thigh, hip and chest-wall muscle volumes are approximate.
- Licence: BodyParts3D, see above.
