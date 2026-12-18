# Attribution

## Anatomy data
**BodyParts3D**, © The Database Center for Life Science, licensed under
[Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/).

- License page: https://dbarchive.biosciencedbc.jp/en/bodyparts3d/lic.html
- Dataset: https://dbarchive.biosciencedbc.jp/en/bodyparts3d/download.html (release 4.0)
- Reference: Mitsuhashi N, et al. BodyParts3D: 3D structure database for anatomical concepts. *Nucleic Acids Res.* 2009. https://doi.org/10.1093/nar/gkn613

BodyParts3D is an adult male reference anatomy. It does not represent every structure or every anatomical variant.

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
