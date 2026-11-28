# Primary-source errata checked in this run

Date: 28 November 2026 (Europe/Berlin).
Reviewer: GPT-6 Astra Pro, `/root`; effort not exposed.
These are proposed source corrections, not changes made to any author's file.
The first two are printed local typos. The third concerns the literal scope of
one identified preprint version. The eleven inherited Stacks errata are carried
in their own table, without being relabelled as eleven new discoveries.

## Ogus

The paragraph immediately preceding Theorem 4.6 on printed p. 313 describes
objects of the small infinitesimal site of Y/S. Its phrase “where U is open in
T” has the wrong ambient variable. The reduced open is an open of Y; U is
nilpotently closed in T. If it were also open in T as a scheme, the nontrivial
nilpotent tests used in the following sentences would be excluded. Replacing
T by Y restores the definition and requires no change to the cohomological
theorem.

The actual printed page was visually inspected in
`work/rendered/ogus_actual313.png`, produced from the supplied PDF. The separate
image initially named `ogus_p313.png` depicts printed p. 312 and is not the
evidence for this correction. Neither image nor a source extract is returned.

## Narvaez Macarro

The proof of Corollary 2.16, printed p. 3009, contains the dual term
`Hom_A(gr_I^{n-1} P,A)`. The preceding exact sequence is

0 → gr_I^n P → P^n → P^(n−1) → 0.

Its finite projective terms make dualization exact, so the last term after
dualization is `Hom_A(gr_I^n P,A)`. This is precisely the n-th symbol module
used in the following sentence. The exponent is a typographical error; the
argument and the corollary remain valid with n. The published PDF and its
rendered p. 3009 were both checked. The supplied preprint and the published
page carry the same slip.

## Bhatt and de Jong

Remark 3.9, p. 9 of arXiv:1110.5001v1, cannot be read as an equivalence with
all algebraic quasi-coherent modules with an integrable connection on X.
The identity X=Spec(Z_p) → Spec(Z_p) is proper and smooth. The nonzero module
Q_p has the unique relative connection because the relative differentials
vanish. Every crystalline test in the stated site has locally nilpotent p,
and hence its ordinary pullback of Q_p is zero. Thus the proposed unrestricted
coefficient correspondence loses a nonzero object. Its de Rham H^0 is Q_p,
whereas the resulting zero crystal has zero cohomology.

The safe replacement is the complete formal coefficient description actually
proved in Lemma 2.8 and Remark 2.9, p. 4, with the compatible formal systems
of Notation 3.5, p. 8: retain p-adic completeness and topological
quasi-nilpotence. This report makes no new unrestricted algebraization claim.
The independent core worker checked the same source and counterexample; see
`bhatt_de_jong_scope_check.md`. The chapter uses the formal PD cohomological
comparison, not the false unrestricted reading.

## Version and catalogue corrections that are not new published errata

- The supplied earlier Esnault–Shiho text calls the crystalline site a
  subcategory in its ordinary/PD comparison. The published 2018 text, p. 2118,
  already uses a natural functor. The final chapter follows the publication;
  this is recorded as a version difference, not a new published error.
- Bhatt's supplied 2017 lectures, §6.1, pp. 40–43, concern the cotangent
  complex and formal étaleness. They do not give the ordinary-versus-PD
  coefficient comparison suggested by the catalogue. No such citation is
  imported into the chapter.
- Fiorot's geometry in the cited paper is smooth, separated, finite type over
  C. Its enlargement is to pro-coefficients and differential complexes. The
  catalogue's suggestion of a nonsmooth theorem is not used.
- In Ogus the result numbered 4.9 is a theorem. Its own proof states a
  compatibility was not checked explicitly; it is used only as historical
  cohomological context here, never as a proof of a new coefficient theorem.
- The December 2025 infinitesimal-cohomology preprint is by Haohao Liu. Its
  supplied version and exact statement/page addresses are retained.

No conjectural source correction, OCR anomaly, or unverified transcription
difference is entered in `LITERATURE_ERRATA.tsv`.
