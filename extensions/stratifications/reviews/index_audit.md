# Final index assembly audit

Date: 2026-11-28 (Europe/Berlin).
Assembler: GPT-6 Astra Pro at effort not exposed, run STACKS_EXT_01_LIBRARY.

This is a deterministic assembly and consistency audit. It adds no mathematical proof check beyond the separately recorded statement comparisons and CHECK_EVENTS receipts.

## Coverage and identities

The six exact-schema tables contain: ENTRIES 259, LINKS 486, CHECKS 732, QUESTIONS 17, OBJECTS 15, TODO 2.
All 46 chapter units have entries: 38 retain E:STACKS_EXT_01 identifiers and eight use E:STACKS_EXT_01_LIBRARY. New chapter identifiers record added exposition and examples, not a claim of mathematical priority. The lifted-Frobenius theorem's provenance explicitly credits Berthelot's theorem and the classical smooth crystal comparison. The documented Bhatt–de Jong counterexample has one additional nonchapter entry; RECORDS remains a 46-unit chapter record.
The literature inventory contains 170 mapped atomic source entries, including 7 Stacks identities. The index emits 49 Stacks source entries in total, including dependencies recorded in the chapter and Stacks statements actually checked in this run. These sets overlap; they are not additive counts of distinct sources.
The twelve original-paper statement identities are linked after direct statement comparison. They remain external existing-index references: their original records, authorship and provenance are not overwritten. The identification maps disclose explanatory additions and restrict equality to the compared primary assertion.

## Literature relations

All 182 genuine literature relation IDs occur in LINKS written_at addresses. Coverage-only rows are excluded from mathematical links; their units remain represented by ENTRIES.
For ordinary ‘the same question in another setting’ rows, the two partly_settles edges encode only the stated shared question. They assert no implication, reduction, equivalence, or proof dependence between the results. The historical §1.8 question is instead traced to the chapter theorem's settles edge; an unanswered archival question is not asserted to be a partial answer. The Bhatt–de Jong erratum row is traced to the specific refutes edge. The Ogus and Narvaez textual-erratum rows have only the chapter-to-question edge and an explicit correction map, never an edge claiming that the erroneous printed assertion answers the question. Proof-dependence edges are limited to actual proof-bearing unit uses and literature relations explicitly classified as proof steps.
Outside result entries contain exact citation addresses; they do not copy statement text. The Q_p witness refutes only the unrestricted algebraic reading of arXiv:1110.5001v1 Remark 3.9. The complete formal coefficient description, Ogus's cohomological theorem, and Narvaez Macarro's valid Corollary 2.16 are not targets of a refutation link.

## Checks and locators

All 445 CHECK_EVENTS rows are represented, preserving the recorded checker, original date, outcome and actual scope. The allowed index check-type spelling is normalized mechanically. 287 additional index rows point to those same grouped source-application receipts for the exact atoms identified by original source-row locators; they do not represent new checks.
Every CHECKS record_at points to an actual row range in the final CHECK_EVENTS.tsv. The 180 inherited CHECK_EVENTS rows were compared byte-for-byte with the supplied prior return, and the assembler verifies the recorded prefix SHA256. Every local ENTRIES statement_at and proof_at is a present file and valid line range; every chapter statement range contains the actual matching label. Where a proof is written inside a labelled remark or example rather than a separate proof environment, proof_at points to that complete labelled unit, preserving the earlier index's evidence convention. All graph endpoints resolve to emitted IDs or an explicitly captured existing index ID. Questions and objects reuse the supplied area/object identities before adding narrower objects and questions.
Historical check scopes are retained as historical evidence; a prior run's relative locator is not reinterpreted as a fresh reading of the current chapter. Citation-address fields do not distribute primary-source extracts.

## Reproduction

Run `python programs/assemble_index.py` from any directory after the final record and literature files are present. The default root is the script's parent deliverable directory. The script requires only the Python standard library and the returned metadata and records. It does not require source PDFs, network access, or the scratch workspace.
The JSON companion records input/output SHA256 values, the existing-index IDs used without rewrite, all relation-ID-to-LINKS-row mappings, and contextual references deliberately not converted into proof dependencies. Run `python programs/check_index_reproduction.py` to repeat the isolated-copy comparison; its result is recorded in reviews/index_reproduction_receipt.json.

The two TODO entries concern the mathematical research questions left by the chapter. They are not unfinished assembly or source-verification tasks.
