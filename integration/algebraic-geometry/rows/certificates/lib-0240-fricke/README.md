# Four Fricke-twist Mordell–Weil sieves

These checks use the original run B workbench. Download and extract its archive for the input equations and point data. The primary and recovery folders both contain a per-file SHA-256 manifest. [Primary workbench](https://drive.google.com/drive/folders/12Zs9duJ-pnpXg8tSWho1AOvGmlrtnfYP) · [Recovery workbench](https://drive.google.com/drive/folders/1fOLuB6ZA8ZW5nl1j_52o_Juf9NnL44JJ)

| Level | Twist | Coefficient moduli | Last prime | Tuples entering the last prime | Tuples surviving |
|---|---|---|---|---:|---:|
| 23 | 161 | 64 | 883 | 8 | 0 |
| 23 | 385 | 64, 256 | 83 | 512 | 0 |
| 31 | 93 | 64, 128, 512, 2048 | 1049 | 8 | 0 |
| 31 | 341 | 24, 96 | 349 | 32 | 0 |

The program `field_checks.py` verifies 16 point equations, 32 square identities, four binary ranks and 106 residue-field groups. The three missing sieve inputs for twists 161, 385 and 93 were reconstructed from the curve equations, the displayed points and the printed prime schedules. The replacement computes the quartic covariant identity, every surviving common rational base parameter and every lift in the coefficient modulus. The level-31 sieve for 341 still had its original finite candidate, and the replay checks every finite mask plus the mod-three independence of the generators.

A separate global calculation now certifies two-Selmer dimension four in each of the four cases. It verifies the cubic class group and the complete S-unit squareclass basis, constructs local elliptic points, and uses the Hilbert pairing to give 10, 18, 10 and 10 independent binary constraints for (23,161), (23,385), (31,93) and (31,341). The four Kummer vectors attain those bounds. The file covering_table.json matches all 168 archived vector indices to 55 quartics on 47 original twists and checks the printed rank-distribution table. The program also reconstructed rank upper bounds for every one of the 55 Jacobians. All 55 agree with the prior table. Fifteen have bound one, 25 have bound two, 14 have bound three, and one has bound five. This proves every auxiliary bound required for the stated 32 original twists. The earlier proof that the product-field local cells contain every original rational point is a separate input.

## Reproduction

The first two programs use the cypari interface to PARI/GP. The third uses SymPy and the recovered workbench’s SHA-256-pinned source verifier. Set WORKBENCH to the directory containing the recovered research and programs directories.

```sh
python field_checks.py "$WORKBENCH" field_groups.json
python selmer_upper.py "$WORKBENCH" selmer_upper.json
python covering_table.py "$WORKBENCH" covering_table.json
python selmer_upper.py "$WORKBENCH" selmer_upper_all55.json --all
python rebuild_sieves.py "$WORKBENCH" 23 161 sieve_23_161.json
python rebuild_sieves.py "$WORKBENCH" 23 385 sieve_23_385.json
python rebuild_sieves.py "$WORKBENCH" 31 93 sieve_31_93.json
python replay_31_341.py "$WORKBENCH" sieve_31_341.json
```
