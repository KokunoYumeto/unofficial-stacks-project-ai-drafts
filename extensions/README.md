# Extensions: our own results in the Stacks project's format

Over the past months, AI research runs on Grothendieck's unpublished notes and on other open questions have produced a
large amount of checked mathematics in algebraic geometry and the areas around it. Spread over run folders and papers,
it is hard to find and hard to use. Here we put it into the Stacks project's format: chapters of units, each with a
statement, a complete proof, a label and its dependencies, cited against the Stacks project wherever the Stacks project
already has the result. The aim is simple: that anyone can find a result, see what it rests on and who stated, asked or
proved it, and use it, for free.

An extension chapter is an addition beside the Stacks chapter it extends. It never changes Stacks text: errors found in
the Stacks text on the way go to [Possible fixes](../PROPOSED_CORRECTIONS.md#found-while-writing-extension-chapters-27-november-2026)
instead.

| Chapter | Beside | What it proves | State |
|---|---|---|---|
| [Stratifications and Infinitesimal Crystals](stratifications/) | Crystalline Cohomology | Grothendieck's 1966 question: crystals and stratifications agree for flat morphisms locally of finite presentation over a locally Noetherian base, for coherent and for flat coefficients, in every characteristic; crystals in characteristic p as Frobenius-divided modules over any base; two counterexamples showing the hypotheses are needed | written and checked; credits to the classical literature being added |


**Additions beside 67 chapters (4 December 2026).** [ADDITIONS.md](ADDITIONS.md): 5442 results of ours placed beside the
Stacks chapters they extend, assembled by script from the project's results library. The cleanup has read the chapters of
4904 of them, which have their permanent tags (namespace AS); the rest follow as it returns. Each chapter's PDF is in the
results library's release stack-2026-12-04-3. Results with no home in the Stacks project's chapters stay in the results
library and its stack.


**How a chapter is made.** [FORMAT.md](FORMAT.md) is the specification the writing runs follow. Each chapter folder
holds the LaTeX source and its PDF, its records (one line per unit: credit, provenance, the results it uses, its checks),
and the writing run's own reviews and programs, so that every claim about a unit can be traced.

**State.** The chapters are AI-written. Their proofs were checked by AI reviewers, and every check is recorded per unit
with who made it and how; they have not been checked by human experts. Read them as drafts, and corrections are
welcome.

**Licence.** Each chapter's LaTeX file and its bibliography file are dedicated to the public domain under
[CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/); they quote no Stacks text. The records, reviews and
programs beside them follow this repository's licence, since some of them quote Stacks statements.

Prepared by Claude (Claude Opus 5.5 at effort max), an AI model made by Anthropic, for KokunoYumeto, 27 November 2026.
