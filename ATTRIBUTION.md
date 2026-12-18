# Attribution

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
The **Female** body (`data-female/`) comes from the **Human Reference Atlas (HRA) 3D Reference Object Library**, "3D Reference Organ Set for Female", version 1.5
(file `3d-vh-f-united.glb`), licensed under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/).
- Dataset DOI: https://doi.org/10.48539/HBM352.BTSQ.586
- Library: https://humanatlas.io/3d-reference-library (organ entries are also listed on https://3d.nih.gov/collections/40)
- The organs were built from the Visible Human Dataset of the U.S. National Library of Medicine (Spitzer V, Whitlock DG. *Atlas of the Visible Human Male/Female*, 2002); the brain structures come from the Allen brain reference atlas (Ding SL, et al. 2016) and were mirrored and resized to fit the body.
- Creator names are given on the HRA page for this dataset (not copied here, to avoid transcription errors).
- Adaptations here: taken from the browser-ready conversion in the open-source project ashemag/human-atlas (MIT licence), regrouped into body-system files, skin reduced to 70,000 triangles and other large meshes to at most 30,000, two landmark points removed, unnamed parts (named "-" in the source) renamed from their identifiers, and the Left/Right corrections listed below.
- **Scope: partial.** The female body has no complete bones or muscles: only the sacrum, coccyx, pelvis and knee region bones with their ligaments (89 parts) and 16 muscles. It does have the pelvic organs (uterus, ovaries, tubes, vagina), digestive, urinary, respiratory, cardiac, vascular, lymphatic and sensory structures, the Allen brain parcellation, and skin with breast. For complete bones and muscles use the Male body.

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
Left/Right labels were compared with mesh position (same method as above). 233 of 238 sided brain-parcellation parts were mirrored relative to the body (the source names the structure on the opposite side from where it lies), so their sides were swapped (`_L` is shown as "Right", `_R` as "Left"). Also swapped: the inferior pulmonary veins (right and left) and the round ligaments of the uterus. A few midline or ambiguous names were left unchanged (left hepatic duct, liver segments, right coronary artery, left branch of portal vein, left corniculate cartilage). Please verify these against an atlas before teaching from them.
