# Final revision and proof-status review

Run STACKS_EXT_01; checker GPT-6 Astra Pro at effort not exposed, /root.
Date: 2026-11-27. Type: targeted proof and revision check.

The entire chapter was read by the adversarial expert and by the Stacks
reader, with their exact snapshots and limitations in the separate reports.
Root checked the arguments while assembling the chapter and compared the
reported disagreements with the source, the independently reconstructed
proofs, and the stated hypotheses. No result of the supplied thirteen-item
paper was refuted or weakened in this run. Every item is rendered in the
chapter; original results are not proved by referring back to that paper.

The changes after the two complete readings were checked individually:

1. The lift in the relative Frobenius formula is raised to the qth power;
   the stray comma in its exponent was removed.
2. The coherent nonflat constant example now has X=S=Spec(Z) and
   coefficient Z/pZ, so nonflatness is asserted in a concrete valid case.
3. The formally smooth comparison says that every test is locally
   stratifying, without identifying the two sites literally.
4. The field discussion invokes coherent comparison for finite presentation
   of all test values before applying the published finite-presentation
   scope of Tonini--Zhang.
5. The structure crystal notation is defined, the node basis is expressed
   without an overlong inline formula, and all source lines fit80 columns.
6. The placement audit found that the nilpotent upper-bound assertion was
   already More on Algebra, Lemma0H82(1). The duplicate proof was removed.
   Remark5.2 cites that result and Example061Z for the Tor spectral
   sequence. Its total-degree-zero specialization gives the ordinary H0
   base-change identity. Root read both intact source units and checked
   the absence of a lower cohomological bound. The expert checked the
   replacement at source and in the final chapter diff.
7. The two uses of that unit now refer to a remark. The last residual noun
   'the same lemma' was changed to 'the same remark'; this is editorial.
8. The integration program recomputes enumeration resets after inserting
   the new chapter, removing the duplicate number65 in the chapter list.
   This changes no original mathematical statement or proof.

The frozen independent reports still give six statement-only re-proofs
by separate instances of the same model, with manuscript comparison only
after the freezes. Later source, expert, reader and revision checks are
separate targeted events. Finite computations support explicit identities
and witnesses; neither they nor this report claim formal verification.

The two extracted lemmas on coherent full faithfulness and lifting a
stratification are credited to the supplied paper's proof arguments, with
this run responsible for their separation, exposition and exact Stacks
citations. Classical formally smooth comparison and Jiang's input have
outside-source result provenance; current-run authorship refers to the
exposition and the checked application.

The Stacks errors found on the way are recorded separately. In particular,
Tag07KQ(4) as printed is refuted by constant modules with zero and identity
maps and zero ideal. Its corrected conditional form is proved in the
errata report. That tag is not a dependency of the chapter. The two proof
corrections to0H82 do not change its valid statement: its nilpotence
exponent is n+1, and its referenced finite-filtration argument also covers
the half-infinite upper-bound interval. These checks are explicit in
reviews/nilpotent_connectivity_source_review.md.

The remaining research questions in the last section are a general
criterion for arbitrary quasi-coherent coefficients and weaker sufficient
conditions on non-Noetherian bases. They are not undecided proof steps of
any asserted theorem. Build, page inspection, source identity, index
schema and payload checks have separate reproducible receipts.

## Final artifact identity

Chapter SHA256: ffdad28c859394e2dd9bddac535869978adb3e6d7700f9f0cdf86925fc2ba06a.
PDF SHA256: 6490f3a2735ec79bb6d2276733dfe814fe3194d2c81d185167582a6cbf48c70a.
The final noun-only correction was checked by root; only page8 changed
in the raster comparison, and root displayed that corrected page again.
All18 final pages have been inspected and pass; reviews/PDF_QA.json
records their actual hashes and observations. The full release validator
passes with36 external Stacks references,13 covered paper items,38
chapter records, six independent re-proof events and no unresolved
references or overfull boxes. The final generated registries include
all attribution and locator corrections requested in record_audit.md.
