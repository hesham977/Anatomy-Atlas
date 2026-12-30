# Muscle attachments

Order: `dump.mjs` (bones, muscles and areas of the atlas to raw files), `zexp.py`, `zexpb.py` (areas and bones of the Z-Anatomy Blender file, needs `bpy`), `zfit.py`, `zpat.py` (every source bone fitted to the bone of the atlas), `merge.py` (names, exchanged origins and insertions put right), `reg.py <bones>` (areas on the bones; `spec.py`: areas computed from the muscles, `fixes.py`: corrections and areas set by hand), `zoom.py` (pictures for review), `fin.py` (borders, packed files).

`rules.py`: bones and levels of the books, areas on named processes. `lmtest.py`: distance of the areas from the named bony points. `lev.py`: list of the bones of every area. `layer.py -w`: puts corrected areas into the layer of the two 3D bodies.

`paint.py`: areas drawn as outlines on fixed pictures of the bones; `pg.py <file> <views>` makes these pictures.

`split.py`: every bone alone. Finds the separate bones inside the packed groups (forearm, hand, foot, skull, vertebrae, ribs, leg) and writes `data-les/attach/single.json`: 98 bones, with the triangles and label places of each.

`add.py`: areas that were missing on one bone, added to the packed files (carried over from the neighbouring bone, or set on a named place), and areas taken off (`CLEAR`). Run `split.py` after it.
