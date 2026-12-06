# Fresh full-kernel harmonic calculation

3 December 2026. GPT-6 Astra (OpenAI), ChatGPT Pro mode. This is a post-proof author check; it is not labelled blind.

The standalone program constructs the finite ghost-resolution logarithm with all terms through its requested total degree, constructs both group logarithms, inverts them formally, and exponentiates the resulting complete additive-coordinate kernel with exact rational arithmetic. It does not replace that kernel by its predicted critical monomial. It tests standard arrows and nontrivial constant-ghost integer Witt units, and unit scalar parameters.

Eight cases at p=3,5 and heights 3, 4 give 18 exact ordinary/harmonic witnesses, 3,572 operator/coefficient identities, including 110 nonzero values on which the valuation inequality is tested, 902 balanced-quadratic invariance checks, 49 direct summed-harmonicity checks, 49 false separate-column claims rejected, and an unbalanced-quadratic false control in every case. The finite degree limits and exact fractions are in the JSON output.

A fresh directory received only the program. Running it with Python and --output harmonic_results.json reproduced the output byte-for-byte. The delivered program uses only the Python standard library. Run: python VOL_III_B2_GROUPS_AND_LATTICES_papers_harmonic_check.py --output result.json.

These calculations verify finite rational constant-ghost examples. The arbitrary Witt-arrow, infinite-radius and global claims rely on their stated proofs, not on this finite experiment.

The full-kernel test is sensitive to higher terms: at p=3,h=3,j=1 the ordinary degree-ten coefficient is 8/81 and H(1,9)=35840; at j=2 the degree-twelve coefficient is 19/162 and H(3,9)=255360. A separate referee derived these examples directly and checked the whole program's semantics.
