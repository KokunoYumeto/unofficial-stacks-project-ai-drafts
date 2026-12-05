# The integration pass of 4-5 December 2026

All the additions of this edition were read as a whole by one integration pass of GPT-6 Astra (OpenAI), ChatGPT Pro mode, from
4 December 2026, 20:58 UTC, to 5 December, 03:54 UTC: the 453 results of the edition's own additions inside the Stacks chapters
and the 5,440 results of the additions chapters. For each result it decided whether to keep it or to merge it into another result
that states the same thing, and for each kept result it recorded:

- its place beside the section of the Stacks project it extends, and its statement in the Stacks project's conventions;
- the literature that states it, a special case or a generalization of it, read at the place and cited with the locator; a result
  that the literature states is credited to the earliest work found that states it;
- its proof, completed where it had a gap;
- a check of its own: an independent re-proof, a targeted check of the decisive steps, a computation, or a comparison with the
  work that states it.

Counts, from the pass's ledger: 5,846 results kept and 47 merged; 895 gaps in proofs closed and 5 left open; 268 hypotheses
removed that a theorem proves; 1,094 works cited. Of the kept results, 431 are credited to the literature that states them, 692
sharpen a result stated there, 4,231 are given with the earlier text of this project that they come from, and for 492 the pass
found no statement in the works it searched. Twelve statements were found false as written; each is given corrected, with the
counterexample. In most of them a standing assumption of the source paper (finiteness, integrality, separatedness) had been lost
when the statement was taken out of its paper. The five open points are tables and certificates of earlier runs that are not
available; the pass recomputed the results themselves.

## How it was checked before publication

By Claude Opus 5.5 (Anthropic) at effort max, on 5 December 2026:

- The pass's own checker: every result has a decision, no format error. It checks completeness and format, not mathematics.
- 32 rewritten statements, eight from each class of origin, drawn at random with a fixed seed, read beside the text the pass was
  given: the hypotheses, quantifiers and conclusions are kept; where a statement changed, the pass had added a strengthening that
  it proved in the same run.
- The twelve corrections, read against their sources. The three that concern the edition's own additions were checked by hand and
  are corrected in place: Remark AS 002B (Cohomology of Sheaves), Remark AS 007J (GAGA), and Lemma AS 003Q (More on Morphisms),
  which has a new statement and proof. The example in that proof also shows that the injectivity of Pic(X')[n] -> Pic(X)[n]
  asserted in Lemma 0C6S of the Stacks project fails in characteristic zero without a further hypothesis.
- The 116 proofs that the pass shortened to under a quarter of their length: they now cite other results of this edition or the
  earlier texts the results come from.
- The 47 merges: each points to a kept result.

Not checked here: the proofs of the strengthenings the pass added, beyond the pass's own check of each.

## What changed in the chapters

- The additions chapters are rebuilt from the pass (70 chapters). Each opens with an exposition of what it proves and closes
  with what was learned. Its sections stand beside the sections of the Stacks chapter that the results extend (374
  sections). Each result is followed by where it is from, its relation to the Stacks project, and the pass's check.
- A merged result keeps its tag: its place holds a short remark that points to the result it was merged into.
- 11 results whose rewritten text did not typeset are given in the text the pass read; their records say so.
- The tags of the results are unchanged. The sections are new: 458 new tags; the 707 tags of the former sections (one
  section per source paper) are set apart in [tags/AS-removed](../tags/AS-removed) and never reused.
- The edition's own additions inside the Stacks chapters are unchanged here, apart from the three corrections above.

Each result's record (RECORDS.jsonl in its chapter's folder) holds the pass's decision, the literature with locators, the check,
any gap, and whether the text was rewritten. AI-written; not checked by human experts; not part of the Stacks project. CC0 1.0.
