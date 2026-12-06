# Finite detector verification

Run in an empty directory containing only the delivered program:

```sh
python VOL_III_B2_GROUPS_AND_LATTICES_papers_verify_reduced_detector.py --output result.json
```

Requirements: Python3 and NumPy. No external files or network are used. Compare `result.json` byte-for-byte with the delivered `VOL_III_B2_GROUPS_AND_LATTICES_papers_reduced_detector_output.json`.

The exhaustive arithmetic routines are adapted from the user-owned first-run checker; this is a fresh rerun, not a claim that those routines were independently authored. The review adds an independent construction from the six basis-generator divided-power assignments and an executable negative control. The multiplication table is derived from the monomial relations.

Expected outcomes: all identities pass at p=2 and3, all three specialization labels give the coordinate vector of uv, and the false divided-square formula at p=2 fails with nonzero residual uv. The arbitrary-index-set extension is proved by the section argument, not simulated by a finite variable loop.

The code checks all pairs of ideal elements, all scalars in the ring, the product and iteration laws, and vanishing tails. It remains a finite computation at two primes; the all-prime argument is printed in the paper.
