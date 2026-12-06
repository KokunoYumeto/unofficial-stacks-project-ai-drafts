# Arithmetic census recovery

Two November assertions now have complete model-by-model evidence. The official content and changed checks are in the two guarded patch streams. The original source ZIPs contain unpublished numerical inputs and are preserved separately.

## Inputs

Download SER_SELMER_OGG__source_2026-12-01_1520UTC.zip from the. Its SHA-256 is 68edf919d7583d945e90b4320a47b38267e6f1dbd3afda77b6fa368906c93554. The two earlier December 1 returns have identical content for every one of the 1124 run-A and 2290 run-B members. See archive-audit.json for individual archive and member-set digests.

Concatenate SER_SELMER_OGG_checkpoint_08.zip.part01 through part04 in ascending numerical order. Both the and the contain all four original components. CP08-Drive.json lists each file's ID, length and hash. The joined 327375013-byte archive has SHA-256 f383de8105a01d1ce1ac01cb059a1c6e0c841d35740d02235a430b01f2b5b55f. All 1055 member lengths and SHA-256 hashes in its original manifest were verified.

## Replay

With Python 3, run these commands in this directory, replacing SRC.zip and CP08.zip with the two downloaded files.

```sh
python replay.py SRC.zip CP08.zip
python partial_replay.py SRC.zip CP08.zip
python quartic-seeds.py SRC.zip CP08.zip
```

The first program recomputes 11529 historical cubic rank/basis entries, both isogeny quotients and all nonzero dual quotient/sign counts, then checks all 4329 historical varying-invariant sextic rank-one indices. Its arithmetic uses exact rational and finite-field operations alongside the archived certified height and descent bounds. The full local Cassels-pairing computation and interval construction are separate proof inputs. The two compact cohort TSVs give per-model independently derived outputs.

The second program compares distinct dated model lists and replays every rank-one marked-coordinate identity in the separate universal-j family. The third checks all 276 distinct GP seed points from four original files on the 130 remaining quartic intervals. They give only one orbit modulo sign and rational two-torsion per model. The three-model November–December difference in ranks, basis assertions and trivial/trivial primary groups remains unidentified. The eight finite open assertions (including both quartic claims) and the separate varying-exponent obstruction are distinguished in eleven-outcomes.json. The lib-0136 and lib-0151 appendix identifies eighteen arithmetic/geometric questions whose resolution needs new mathematics beyond locating an omitted historical data file.

The archive scan used 190 physical ZIPs with 277118 direct entries, checking all 342 base/delta or large-data recipes and exact logical sizes against hashes where possible. The 336 recipes relevant to cubic, quartic, varying-invariant sextic or universal-j families are listed individually, with any physical suffix and digest matches. The one excluded file was a text-only copy of a ZIP member list. Drive name queries and direct parent inventories are recorded separately. No full source papers or source archives are included here.
