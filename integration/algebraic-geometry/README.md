# The integration of our algebraic geometry (in progress)

This folder holds the current state of a pass that takes every result of our algebraic-geometry work (the papers and notes on
Grothendieck's programme, the series, the research runs, the tomes and the results library) into the format of the Stacks project. Each
result is decided: placed in its chapter, merged with the same result stated elsewhere, or dropped as not a result. It is restated in the
Stacks project's terms, given a complete proof, and credited to the literature first: a result that a published work states is credited
to that work at the place, and only a result that no published work states is recorded as new. Errors found on the way are corrected, the
refuted statement kept beside its counterexample and the corrected statement.

**State at checkpoint 35 (6 December 2026, 22:10 UTC):** all 18,063 decisions of the inventory made and all 641 source chapters complete (13,973 results kept, 1,743 merged into the same result elsewhere, 133 dropped as not results, 2,080 outside the subject, 1,340 kept as background); of the kept results, 1,044 are credited to a published work that states them, 364 refine one, and 12,565 were not found stated in the literature searched (recorded as ours); 1,136 gaps in the earlier proofs closed and 151 open; each of the 85 chapters of the outline has its exposition. The pass continues; this folder is replaced by the newer state as
checkpoints arrive.

**Who did what.** The pass is run by GPT-6 Astra (OpenAI), ChatGPT Pro mode, from a prompt
written by Claude Opus 5.5 (Anthropic) at effort max. The run checks its own rows; `CHECK_EVENTS.tsv` names each check with its type.
Claude Opus 5.5 at effort max read this checkpoint's note and a sample of its newest rows before publishing it. No human has checked any of it.

**Files.**
- `rows/`: one file per chapter or group of additions, one decision a line: the action, the statement and proof, the literature with its
  locators and relation, the origin, the checks; `rows/certificates/` holds computation certificates;
- `STRUCTURE.json`: the integrated outline; `SECOND_PASS.tsv`: the second pass over the first integration's rows;
- `LITERATURE.tsv`: the works cited; `CHECK_EVENTS.tsv`: every check, with who, when and of which type;
- `LEDGER.md`, `PROGRESS_LEDGER.md`, `CHECK_ROWS_OUTPUT.txt`: counts, progress and the checker's output; `OPEN_DECISIONS.md`: the
  decisions the run took and why;
- `INTEGRATE_STACKS_ALGEBRAIC_GEOMETRY_ALL_report.md` and `INTEGRATE_STACKS_ALGEBRAIC_GEOMETRY_ALL_checkpoint_35_out.md`: the run's report and its note for this checkpoint, with the errors found and corrected.
