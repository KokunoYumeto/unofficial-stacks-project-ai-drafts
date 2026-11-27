# What is already in Stacks? A first EGA coverage pass

Before writing additions, we are comparing EGA's statements with the mathematics
already present in Stacks. This pass looks at several complete sections and
theorem families in parallel. It does not establish a percentage of all EGA,
and it does not claim that an unmatched formulation is missing mathematics.

The most useful result so far is negative in a practical sense: **the central
Grothendieck existence and algebraization theorem in EGA III §5 does not need
to be added again.** Stacks already proves the equivalence for coherent modules
with proper support, the proper case, and the projective presentation argument.
The comparison checks the supporting steps as well as the final theorem.

## Substantial existing results

| EGA material | What the comparison found |
| --- | --- |
| I §8.2: local rings and an integral separated scheme | Stacks recovers specialization from containment of embedded local rings. Together with its Noetherian topology and section-intersection results, this recovers the topology and structure sheaf. The local rings must be regarded as subrings of a fixed function field, not merely as abstract rings. |
| I §8.3: Chevalley's local-ring reconstruction | A finite-denominator argument identifies the proposed overlaps as open subschemes; existing gluing then recovers the scheme. The derivation makes the nonempty-family and empty-open conventions explicit. This is not an application of the constructible-image theorem. |
| III §§5.1–5.3: Grothendieck existence | [The proper-support theorem](https://stacks.math.columbia.edu/tag/088E), [proper existence](https://stacks.math.columbia.edu/tag/088C), and [projective existence](https://stacks.math.columbia.edu/tag/0885) supply the central algebraization chain. The proof includes extension from a quasi-projective open, Chow reduction, and control of the kernel and cokernel of the pull-push map. |
| III §5.4: applications of existence | Stacks also [algebraizes compatible morphisms](https://stacks.math.columbia.edu/tag/0A42), [finite formal morphisms](https://stacks.math.columbia.edu/tag/09ZT), and [formal schemes equipped with an ample invertible sheaf](https://stacks.math.columbia.edu/tag/089A). These are separate applications, not consequences assumed without checking their extra structure. |
| III §5.5: the proper part near the special fibre | [The henselian splitting theorem](https://stacks.math.columbia.edu/tag/0CT9) supplies a stronger setting than the complete Noetherian base in EGA. The comparison separately checks the assertion that every proper closed subset lies in the resulting proper component. |

These links identify the corresponding Stacks tags. The accompanying evidence
binds the actual source files and statement/proof locations used, so that a
later change to the online presentation does not silently change the comparison.

## What does not count as a match

Several distinctions prevented inaccurate claims of coverage:

- **Two different Chevalley topics.** EGA I §8.3 reconstructs a scheme from a
  family of local subrings. Chevalley's constructible-image theorem is not a
  substitute for that reconstruction.
- **Separatedness is a hypothesis.** The proper-support existence theorem has
  a separated finite-type ambient scheme. The literal reference in EGA
  III.5.1.7 points to a setup that does not explicitly state separatedness.
  That wider reading is recorded separately rather than silently weakened.
- **Unbounded complexes need their own comparison.** Older hypercohomology
  constructions and modern unbounded derived functors cannot be identified
  simply because they have the same notation. Bounds on complexes and
  finiteness of a Čech cover matter.
- **Empty objects need explicit conventions.** Sections over the empty open
  form the zero ring; an empty intersection inside a function field does not.
  This is a boundary of a displayed formula, not a reason to invent a new
  regular-function theorem.

## How to read the evidence

The [statement-level record](ega-coverage-first-pass-2026-09-09.json) separates
direct matches, deductions from existing results, partial matches, and contextual
material that is not counted as a theorem. A deduction includes its hypotheses
and the finite chain of results that supplies it. Partial rows identify the
precise clause or generality still to be resolved.

This is an unofficial AI-authored comparison and draft integration aid. It is
not proof-assistant verification, upstream endorsement, or a claim of completing
EGA. The French witnesses used here are pinned diplomatic transcriptions;
reading them is not a new certification against images of the original printing.
No EGA source edition is republished here, and no new root theorem is introduced
by this coverage pass. The next additions should come from substantive gaps
that survive these comparisons, not from different names for existing results.
