# Reproduction of the three finite-monoid audits

These programs and receipts are newly written. They use Python 3 and a C++17 compiler. Only the exact normalized-bar calculation in rees_ideal_counts.py requires SymPy.

## Positive rational second homology

For a finite monoid with completely simple minimal ideal, Dennis Sweeney, *Homotopy Types of Small Semigroups*, Corollary 2.8, identifies its classifying space with that of its maximal subgroup if the ideal has just one row or column. Such a finite group has zero second rational homology by averaging. A positive monoid of size at most ten therefore has a rectangular minimal band with at least two rows and two columns, or a minimal ideal of shape 2 × C₂ × 2. The identity is outside the ideal in each case.

For a rectangular band, label the point in row i and column j by ci+j, where c is the number of columns. Give the identity the next label. Every further element acts from the left by a row transformation and from the right by a column transformation. Sorting these pairs removes arbitrary permutations of the further labels. Retain the least multiset under the permutation groups of the rows and columns. Within this fixed multiset, the product of two outside elements can be any label having the required composite actor. All other products are forced. A completion is associative exactly when all triples of outside nonidentity elements associate. Equations involving a band point follow from the assumed transformation products and commutation of left and right actions on the band.

Let R be the rational monoid algebra and e a band idempotent. The augmentation kernels V and W of Re and eR are the row and column augmentation spaces. The two augmentations have projective middle terms, and eV vanishes. Dimension shifting therefore gives H₂(BM,Q) = W ⊗_R V. On bases of differences this is the quotient of the tensor product over Q by the actor balancing relations. This justifies an exact rational rank test before assigning the outside products. For sizes below ten all two-sided shapes are enumerated, including those with H₂ zero. At size ten the positive test comes first.

The C++ program tries every allowed label with propagation of already forced associativity equations. It sums automorphism counts of completed tables over the fixed multiset and divides by the size of its stabilizer, by orbit counting. Its optional word export chooses the lexicographically least outside block under precisely this stabilizer. Because the minimal ideal is characteristic, every monoid isomorphism is among the row, column and outside permutations used here.

For the other minimal ideal, normalize the first row and column of the sandwich matrix to the identity. Its one free entry is b in C₂. The eight-element ideals are distinct because their idempotents form a subsemigroup exactly for b=0. At nine one only adjoins the identity. At ten an additional element induces a left and a right multiplier of the ideal. Each multiplier is determined by the images of the two row or column generators. Enumerate these image pairs, impose the linking and commutation equations, and try all ten values for the square. Test associativity literally, then identify isomorphic tables under the automorphism group of the minimal ideal. Each resulting table has its second rational Betti number computed from the normalized bar boundaries in degrees two and three. For b=0, 25 labelled laws give 14 classes, eight positive. For b=1, 19 laws give eight classes, six positive.

In the following commands, F denotes a file of input families, W the optional list of emitted words, and n an integer from 5 through 10.

```sh
c++ -std=c++17 -O3 band_tables.cpp -o band_tables
python band_families.py "$n" > F
./band_tables words < F > W
python rees_ideal_counts.py words
```

For each n, collect the last field of each band output line beginning with “word”, together with the last field of each group-case output line beginning with “word n”. Sort as ASCII strings, append one newline to every string, concatenate and hash with SHA-256. The complete results are in band_digests.json. There are 510, 8,046 and 157,145 distinct words for orders eight through ten. Each has n² digits. These representatives use the explicit normalization above. A digest from any different normalization requires canonicalizing both lists under a common convention before comparison.

## Ordinary monoids and opposition

Running monoid_words.py with argument 6 regenerates all identity-fixed laws of orders one through six, partitions them by all identity-preserving label permutations, and computes the SHA-256 digests of the sorted lexicographically least full words. Each digest agrees with the corresponding digest in the attached first-pass receipt small-monoids-and-connected-categories.json.

Compile monoid_burnside.cpp as above and run the binary for each n from one through seven. It enforces associativity and equivariance under one permutation from every conjugacy class of the group on the nonidentity labels. For the second fixed-set count it combines that permutation with transposition of the table. The output gives the conjugacy class weight, the number of invariant labelled laws, and the number invariant under the combined anti-automorphism. Weighted orbit averages give the ordinary and opposition counts. The fixed-set counts are in fixed_law_counts.json. For order seven the identity term counts 18,507,440 labelled laws. The orbit averages are 31,559 and 17,730. The published values are independently visible in Distler, *Classification and Enumeration of Finite Semigroups*, Table A.18, and Sweeney, Table 3.

## The two right-action enumerations

Run rees_act_counts.py. Each idempotent on the labelled state set has an image U. Enumerate every involution of U, every section of the idempotent and every retraction onto U. Retain exactly the tuples satisfying the one sandwich relation. Each accepted tuple defines a right action, and the action recovers that tuple from the four ideal generators. Avdeyev and Kozhukhov, *Acts over completely 0-simple semigroups*, Theorem 5, equations (10) and (11), provide the general description. Explicit permutation orbits partition the labelled sets. Every generated orbit is verified to lie within the as yet unused records. The program also reports the split by the size of U.

## Historical clauses and scope

The manifest gives no entry for outputs/positive_corners/, outputs/monoid_census/, monoid/certificates/source10_complete_manifest.json, or monoid/code/rees_c2_nine_acts.py. Searching the delivered files for these paths and their TeX-escaped spellings returned the assertions about them and the first-pass records. No literal positive catalogue, four action lists, or independent FINMON_CP2-side canonical monoid digests suitable for the historical comparisons were recovered. The later FINMON_CP2 sources in units/SOURCES.tsv are particular proof extracts. Their paths identify a later checkpoint, but they do not include the missing outputs. The archive and workbench links on Hexagon 2611.01426v2 were checked. The version page describes a new check of its explicit small models and the earlier bounds. No historical catalogs were recovered from these links. The first-pass RESIDUE-side digest agrees with the fresh enumeration, which is a comparison against the supplied receipt. A literal FINMON_CP2-to-RESIDUE comparison still needs the FINMON_CP2 tables or comparable digests.

The census summary has no incoming base use. The unrestricted monoid census is cited by that summary and by the sixteen-arrow obstruction for four-object topological models. The two-action census is cited by the two seventeen- and eighteen-arrow Rees-source obstructions. The other item stores were searched by the three original labels. The claims serve the enumerative study of the classifying homotopy type of small categories. Their underlying counts and the three historical clauses are preserved in the audit rows.
