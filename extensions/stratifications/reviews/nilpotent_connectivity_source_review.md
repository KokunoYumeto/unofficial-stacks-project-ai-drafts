# Placement review: nilpotent connectivity and degree-zero tensor product

Reviewer: GPT-6 Astra Pro, effort inherited/not exposed, run STACKS_EXT_01,
`/root/independent_comparison`. Date: 2026-11-27. This is a targeted source
and placement check after exposure to the manuscript and chapter proofs.
It is not a further independent reconstruction.

## Result and exact source scope

The first assertion of the chapter's `lemma-nilpotent-connectivity` is
already a direct special case of **More on Algebra, Lemma 0H82**, label
`more-algebra-lemma-bounded-above-mod-I`. The full statement and proof were
read at `stacks/more-algebra.tex:24109-24152`. Its statement allows any
ring, any ideal, and an arbitrary object of the unbounded derived category.
If derived reduction modulo the ideal has no positive cohomology, part
(1) gives the same assertion modulo every positive power of the ideal.
For a nilpotent ideal, choose a power equal to zero. This gives the
chapter's desired conclusion immediately, without a finite-generation,
Noetherianity, or lower cohomological boundedness assumption.

This is stronger and more precisely applicable than the printed statement
of Tag 0H75, which specifies finite integral Tor-amplitude endpoints. Tag
0H83 also detects the upper bound for derived complete complexes, but
assumes a finitely generated ideal and is unnecessary here.

For the second assertion, **More on Algebra, Example 061Z**, label
`more-algebra-example-cohomology-complex-tensored`, supplies the exact
spectral sequence needed. The full example and explanation were read at
`stacks/more-algebra.tex:15158-15189`, as was its cited first-quadrant
convergence lemma at `stacks/homology.tex:6671-6693`. After the upper bound
has been established, represent K by a nonpositive cochain complex and
index it as a nonnegative chain complex. For an arbitrary module M, the
first Tor spectral sequence has terms

    E^2_{i,j} = Tor_j(H_i(K), M),   i,j >= 0.

Only `(i,j)=(0,0)` contributes to total degree zero. No differential can
enter or leave that corner. Consequently

    H^0(K tensor^L M) = H^0(K) tensor M.

Take M to be B' viewed as a B-module. This is the requested formula for
every ring map B -> B'. The first quadrant is bounded on each diagonal,
so arbitrarily negative cohomological degrees of K cause no convergence
problem. Neither flatness nor finiteness of M is needed.

The short search did not locate a separately labelled lemma whose literal
statement is this H^0 formula. Example 061Z is an exact sufficient source,
and the formula is its degree-zero specialization. This report makes no
claim to an exhaustive search of all Stacks chapters.

## Recommended replacement in the chapter

Replace the independent bridging lemma and its repeated filtration proof
by an explanatory remark citing the two existing results. The following
is original proposed chapter text, not a quotation from Stacks:

```tex
\begin{remark}
\label{remark-nilpotent-connectivity}
Let $I\subset B$ be a nilpotent ideal and let $K\in D(B)$.
If its derived reduction modulo $I$ has no positive cohomology, then
$K\in D^{\leq0}(B)$: apply More on Algebra, Lemma
\ref{more-algebra-lemma-bounded-above-mod-I}(1) to a power of $I$
which is zero. Moreover, for every ring map $B\to B'$,
$$
H^0(K\otimes_B^{\mathbf L}B')=H^0(K)\otimes_B B'.
$$
This is the total-degree-zero term of the spectral sequence in
More on Algebra, Example
\ref{more-algebra-example-cohomology-complex-tensored}.
Neither assertion requires a bound on the negative cohomological
degrees of $K$.
\end{remark}
```

The chapter should credit these as existing results. Its new remark is
an application and explanation, not a newly obtained connectivity lemma.
Change subsequent chapter references and regenerate locators and records
after the source edit. No chapter or original Stacks source was edited
by this reviewer.

## Two corrections in the proof of 0H82

The statement of 0H82 is correct. Its proof contains two small defects
which have definite repairs and do not require stronger hypotheses.

### Nilpotence exponent at line 24135

After reducing to an R-module N annihilated by I^n, the proof uses the
square-zero extension R' = R/I^n direct-sum N. Its kernel J over R/I is
I/I^n direct-sum N. The printed assertion that every product of n
elements of J is zero is false. The exponent **n+1** suffices.

Indeed, a nonzero product can have at most one factor from N, since
N^2=0. A product of n+1 elements of J with no N factor vanishes in
R/I^n. A product with one N factor has n factors from I and vanishes
because I^n N=0. Conversely, for n=1, I=0, R=N=F_2, the kernel N in
the dual-number square-zero extension is nonzero. Thus exponent n
does not suffice even in the smallest case. Replace n by n+1 in the
parenthetical sentence. Nilpotence itself was never in doubt.

### Half-infinite amplitude at lines 24143-24144

The proof invokes Tag 0H75 with the interval `[-infinity,0]`, while the
printed statement of 0H75 assumes two integral endpoints. Its actual
proof, read at `stacks/more-algebra.tex:17306-17345`, works unchanged
for the half-infinite interval. The invocation should say so explicitly.

Here is the complete justification of that extension. Write S for R',
C for S/J, and L for K'. Suppose L tensor^L_S C belongs to D^{<=0}.
For a C-module V, derived tensor associativity gives

    L tensor^L_S V = (L tensor^L_S C) tensor^L_C V in D^{<=0}.

The last inclusion follows by a nonpositive flat resolution of the
nonpositive complex and a nonpositive free resolution of V, or the
usual right t-exactness of derived tensor. For any S-module W, its
finite filtration by powers of the nilpotent ideal J has successive
quotients annihilated by J, hence C-modules. Derived tensoring its
short exact sequences with L gives finitely many distinguished
triangles. The nonpositive subcategory is closed under extensions, so
L tensor^L_S W is nonpositive. In particular take W=S to obtain the
required upper bound on L. This argument imposes no lower cohomological
bound, no ideal finite-generation assumption, and no finiteness of W.

Thus the correction is an explicit scope clarification of an existing
finite-filtration argument. It does not refute 0H75 or 0H82, and it does
not change the chapter's mathematical assertions.

## Receipts and source identity

`reviews/nilpotent_connectivity_source_receipts.json` records both source
units, hashes, exact line ranges, hypotheses, reviewer and outcome.
`reviews/nilpotent_connectivity_errata.tsv` contains the two suggested
source-proof corrections for merging into the final errata ledger.

The entire `stacks/more-algebra.tex` file read here has SHA256
`ebd7a98350960545d81d56202c18f91ba33dbc0a44c19d53510ead45677e471e`.
The pinned source remains unchanged.
