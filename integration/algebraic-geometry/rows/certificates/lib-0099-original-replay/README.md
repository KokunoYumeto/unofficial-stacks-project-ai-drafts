# The characteristic five-point exclusion and the paired descent characters

The source catalog and reproduction programs concern the original 17 November 2026 checkpoint 10 of GT_TOWER_CHECK. The input list pins the full Git commit, original blob identifiers, sizes and SHA-256 checksums. Only our arguments, decisions, programs and receipts appear in this package.

The quaternion program reconstructs the characteristic class-two detector from words in the free group, including every Schreier difference and affine fibre. Its exact result reports six matrices with 81 centralizing lifts apiece, giving 486 such lifts in 236,196 trials. The generator was vectorized and its row-reduction memory bounded. Its full generated JSON and the separate verifier’s definitive counts matched the historical data. The paired parity check uses a separate smaller detector with eighteen coupled pairs of modulo-four and modulo-three CM exponents.

The six-step sphere replay starts from the four archived 52-dimensional braid matrices, using the two that generate the mixed two-letter image. It reconstructs the four-point group of order 216, all 630 maps, all 8,192 edges of the quotient Schreier graph, and the ordinary index of $2^{13}3^{208}$. To limit memory, the final pass retains the orbit-coordinate vectors and their reduced bases instead of a second copy of every complete source weight. It checks every full orbit vector before discarding it. All mathematical data in every original result JSON agree under reconstruction, including the explicit words and bracket witnesses. SHA comparisons for file paths and NumPy transport containers are recorded separately in sphere-results.json.

The additional independent arithmetic check enumerates the entire $3^8$ affine fibre at all 36 potential modulus-twelve centralizers, and checks all 90 squares/within-factor commutators, 375 between-factor commutators and 23 centralizer rows at the marked binary cover in the paired descent proof. It computes the four normalized affine cocycles on four letters directly. The remaining two open tasks are the complete genuine-source pentagon census at the much larger explicit separating level, and the further mixed-quotient images specified in the composite source. The abstract character dimension and paired shift images are proved.

Run with Python 3, NumPy and SymPy. Use the original source directory privately. The whole replay uses its original code and a bounded-memory, algebraically equivalent transformation of two row reductions.

```sh
python fetch_originals.py /tmp/gt-checkpoint-original
python linear_checks.py /tmp/gt-checkpoint-original/code
python quaternion_replay.py /tmp/gt-checkpoint-original/code /tmp/gt-quaternion-replay
python sphere_replay.py /tmp/gt-checkpoint-original/code /tmp/gt-sphere-replay
```
