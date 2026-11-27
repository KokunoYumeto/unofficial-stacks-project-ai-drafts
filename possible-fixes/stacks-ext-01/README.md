# Possible fixes found while writing extension chapters (27 November 2026)

One patch per Stacks tag, each against the official Stacks source at
[`a04446e`](https://github.com/stacks/stacks-project/tree/a04446e57ec1fbc252a871afcec7752fb2807b14) (still the official
master on 27 November 2026) and checked there with `git apply --check`. The explanations are in
[Possible fixes](../../PROPOSED_CORRECTIONS.md#found-while-writing-extension-chapters-27-november-2026). These are
proposals: they are not integrated in this draft.

| Patch | Tag | Statement | File |
|---|---|---|---|
| [07KQ-crystalline.patch](07KQ-crystalline.patch) | 07KQ | Lemma 60.16.1 | `crystalline.tex` |
| [07LJ-crystalline.patch](07LJ-crystalline.patch) | 07LJ | Example 60.22.1 | `crystalline.tex` |
| [0A6W-dualizing.patch](0A6W-dualizing.patch) | 0A6W | Lemma 47.12.1 | `dualizing.tex` |
| [0H82-more-algebra.patch](0H82-more-algebra.patch) | 0H82 | Lemma 15.90.7 | `more-algebra.tex` |
| [0EUI-morphisms.patch](0EUI-morphisms.patch) | 0EUI | Lemma 29.47.10 | `morphisms.tex` |
| [023T-descent.patch](023T-descent.patch) | 023T | Proposition 35.5.2 | `descent.tex` |

The two crystalline patches touch different lines and apply together.
