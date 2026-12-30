# Names and texts in 12 languages (data/txt/)
`gen.py` writes `data/txt/<language>.json` from the lists in this folder: `org`, `mus`, `extra`, `add` (names) and one file per language with the sentences of `src.json` in the same order (`#10`, `#20` … only count the lines). Italian names of other structures come from the TA2 table that ships with Z-Anatomy (CC BY-SA 4.0). The texts were not read by a native speaker of every language.

Other 3D structures: `fam` (patterns such as nerve roots, discs, phalanges), `wd` (published names from Wikidata, CC0, matched by FMA number or English name; its input `wd.json` is a query result and is not kept here) and `comp` with `lex.txt` (names put together word by word). About 3,700 of the 5,192 names have an Arabic form this way, about 2,400 a German one; the rest is shown in Latin or English.

`fix.json`: names corrected by hand after the automatic step. Write them over `data/txt/` last, every time these files are made again.

`md_names.json`: names of the parts of the enlarged models added in ui94.

ui114: the 1,585 names of structures that were still shown in English in Arabic were translated by hand (in `fix.json`); every structure now has an Arabic name.

ui115: keys that begin with `b:` in `fix.json` are the words of the detailed brain and reproductive views (`tb()` in `i18n.js`).

ui119: the `b:` keys also hold the origin, insertion, nerve and action of the muscles (`data-les/muscles.json`, `attach.js`).

December 2026: all texts of the enlarged models are in Arabic; the models of the female organs are also in French, Spanish, Portuguese, German, Chinese and Hindi; all texts of all models are also in French, Spanish, Portuguese, German, Chinese and Italian; the names of the parts and the notes also in Hindi (all in `fix.json`). Not yet read by a native-speaking doctor.
