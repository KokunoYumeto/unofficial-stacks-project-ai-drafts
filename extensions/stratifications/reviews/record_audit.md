# Audit of records, placement and index staging

Reviewer: GPT-6 Astra Pro, effort inherited/not exposed, run STACKS_EXT_01,
`/root/independent_comparison`. Date: 2026-11-27.

This is a **targeted metadata and source-placement audit**. I had already
read the manuscript proofs and the whole chapter. It is not a new
independent re-proof, a second complete mathematical review, or a formal
certificate. I did not edit the generated records, their generating
program, or the chapter.

## Scope and snapshot

I read `FORMAT.md` and `INDEX_FORMAT.md`, all RECORDS objects, all placement
rows, the index entries and links, the check-event classes and their
underlying reports, and the original paper's supplied index entries. I
compared each of the twelve pre-existing paper result identifiers with
its current record. The paper's definition has no pre-existing EID;
splitting it into explicitly indexed conventions is legitimate.

Root was regenerating the tables during this audit. To avoid silently
mixing versions, I froze the following snapshot at
**2026-11-27T20:16:32.726829+00:00**. Earlier provisional findings were
sent to root as they arose; later changes acknowledged below do not
change the identity of this audit snapshot.

| File | SHA256 |
|---|---|
| RECORDS.jsonl | `37b8b2e189269030ff47964ee61761cd88e46e0ea23cafad91a1f2663d49489e` |
| CHECK_EVENTS.tsv | `43358fac5cc86f4349c50eabcb3fa3c3939da8aa15110e53309bd859cb8983f1` |
| PLACEMENT.tsv | `103e6f92aaf223f8ebc84dbc4f642b27f6030f6b6868afb05a84a0023b2685cb` |
| UNITS.tsv | `b01bccdb8915f4cd3b06ddae40f437b45f80ae708a2e4285bccccf2a527dc324` |
| INDEX_STAGING/ENTRIES.tsv | `eaf1782a17f05c896d2b7fa09202828898014cc5d98e0e07d5f01bf96c8bcca9` |
| INDEX_STAGING/CHECKS.tsv | `e26780bb7cd9b54d5deb6ad76ec3c9d5851a9023f1124494f7b0df1e64516f24` |
| INDEX_STAGING/LINKS.tsv | `70aafad9bf87e3824cbecc2e3f023056bee4b2fdd6e736813b692f125a5294eb` |
| INDEX_STAGING/OBJECTS.tsv | `338dcfd6d5c032e9e49d31f833100c96bf6ae481d205c58daef9807da908a02d` |
| INDEX_STAGING/QUESTIONS.tsv | `48074280cf598064e0984e906eba350b1b9bbd62c1806079bbc1d73faa62a83b` |
| INDEX_STAGING/TODO.tsv | `962f7c253467fe0adc189ad1209a07fd6be4a08baa703bd76b24bfe5e35c3d22` |

The snapshot contains 38 chapter records, 13 paper-unit crosswalk rows,
177 events, 71 index entries, 141 index check rows, 92 links, five objects,
five questions and two research TODOs. The twelve section records have
intentionally empty `index_eid` fields and are not separately indexed as
mathematical results. Their check-event statement identifiers are local
record identifiers, not dangling index entries.

## Findings that require or required changes

### 1. The nilpotent connectivity input is already in Stacks

This was the substantive source-placement discovery in this audit.
`more-algebra-lemma-bounded-above-mod-I`, Tag **0H82**, part (1), gives
exactly the unbounded-below connectivity implication needed in the
chapter, by choosing a power of the nilpotent ideal equal to zero.
No finite generation or Noetherianity is needed. The earlier finite
Tor-interval citation 0H75 alone was not its literal statement.

The H^0 base-change formula follows from the total-degree-zero corner
of `more-algebra-example-cohomology-complex-tensored`, Tag **061Z**.
The complete checked source scope and a minimal replacement remark are
in `reviews/nilpotent_connectivity_source_review.md`; exact receipts are
in `reviews/nilpotent_connectivity_source_receipts.json`.

Recommendation: remove the duplicated filtration proof and identify
the application as exposition of existing source results. Root agreed
to replace the lemma by a citation-based remark and regenerate the
cross-references and records. This change must be reflected in RECORDS,
PLACEMENT, ENTRIES, LINKS and final check locators. It changes no paper
result and does not invalidate the frozen independent reconstructions.

The source review also records two definite local proof corrections in
0H82: the square-zero-extension nilpotence exponent is n+1, and the
half-infinite version of the 0H75 proof needs to be stated explicitly.
Neither source lemma is false. The complete finite-filtration
justification is in that review, with proposed errata TSV rows.

### 2. Result provenance must distinguish cited results from new exposition

At the snapshot, `remark-formally-smooth-comparison` and
`remark-derived-comparison` have current-run result provenance in the
record and index even though their credit fields correctly identify
Grothendieck, Jiang and the Stacks translation inputs. Their mathematical
source provenance should be `outside:` or `known:` with exact locators;
the current model belongs in writer/application provenance. Root has
implemented this distinction in the generator during the audit.

There is a related point for extracted manuscript arguments.
`lemma-coherent-full-faithfulness` is organized as a new chapter unit,
but its Hom-equalizer argument is already in the supplied paper's proof
of `thm:coherent`, `ours/paper/main.tex:213-240`.
`lemma-lift-stratification` likewise expands the argument at
`ours/paper/main.tex:242-251` and its flat-coefficient continuation.
Keeping `renders: new` is correct for newly separated chapter units;
their credit should say that the arguments are extracted/expanded from
the prior paper, rather than leaving only the default current-run bridge
credit. This is attribution, not a mathematical defect or a demand for
another independent check.

The common writer string attached to all twelve paper results mentions
the Frobenius/cusp drafting worker even on unrelated units. It is best
made unit-specific: root for its units, the named worker for its actual
drafting contribution. The prior paper model/run strings themselves
are faithfully preserved.

### 3. Placement tag lists must match the particular unit

The first generated PLACEMENT version used a repeated generic reason
and tag bundle for many of the thirteen paper items. This gave, for
example, the counterexample rows the completion/Ext/Tor tags used in
the comparison theorem, and omitted the actual 0CNF input from the
universal-homeomorphism row. Root individualized the reasons, then
replaced the tag bundles by the actual direct dependencies while this
audit was in progress. I read the updated first thirteen rows and the
changes match the chapter's direct citations. Dependencies reached
through a chapter theorem need not all be repeated in a placement cell.

The new 0H82/061Z reuse must also be added. The conclusion that none of
the thirteen original ordinary comparison/counterexample assertions was
located verbatim in the pinned Stacks source is separate from the fact
that numerous exact algebraic ingredients already exist there. The
placement table should continue to distinguish those two claims and
should not imply an exhaustive theorem database search beyond the
actual source work.

### 4. Historical archive locators need explicit external qualification

All twelve reused paper EIDs initially carried bare `also_at` paths
beginning `grothendieck_archive_transcription_...`. These preserve useful
prior-index history, but those paths are not relative paths in the
returned ZIP. Under INDEX_FORMAT they therefore look like dangling
local files. Root has changed their representation in the generator to
`cite: supplied prior index/archive locator ...`. This retains the
history without pretending the original archive files are packaged.
Current `statement_at` and `proof_at` remain the chapter's actual local
line ranges.

### 5. Identify the actual checker for computation and errata events

The snapshot's eight ordinary computation rows use `who = ... run
workers`, and several errata rows use `... source-review workers`.
These rows accurately limit finite testing and do not claim formal
verification, but the table specification calls for one checker per
check. Use the actual worker who ran or reviewed the identified program,
or root if root actually reran it. If one row combines outputs from
different checkers, split it or record the concrete current rerun by a
single checker. Do not infer an execution from the mere presence of a
JSON output. Root was told of this correction.

The source-review receipts already identify their actual readers, so
the errata reviewer names can be recovered without inventing new checks.
The newly added 07KQ counterexample/corrected-statement events identify
the comparison worker and accurately describe the checks performed.

### 6. Complete the final revision receipt and regenerate after the edit

Every root targeted-check event names
`reviews/final_revision_review.md`. That report did not yet exist when
the snapshot and path checks were made. Root confirmed it is planned.
It must exist before delivery and record the actual final chapter hash,
including the new citation-based connectivity remark. The prior expert
and reader reports intentionally refer to their own reviewed hashes;
their existing per-unit events correctly point to those reports rather
than claiming a new independent reconstruction of the final file.

After changing the chapter, regenerate all local line locators and
event-row locators. The current expert event for the replacement remark
should cite the new source-placement review as appropriate, rather than
silently treating the earlier whole-chapter hash as the replacement's
exact text.

## Checks that passed

The following were actually checked, partly by a small read-only parser
and partly against the reports and sources. The parser did not edit any
generated file.

- All six INDEX_STAGING headers match INDEX_FORMAT exactly. Kinds, check
  types, date formats and recorder strings are permitted by the schema.
- No duplicate EIDs, QIDs or OIDs were found. All twelve existing paper
  result EIDs are reused, with their prior run aliases retained. The
  definition convention has no pre-existing paper EID to reuse.
- Every RECORDS check ID exists, and its event names the corresponding
  record's statement. The deliberate section-ID convention is handled
  consistently. Every nonsection record EID has an index entry.
- Every `a`, `b` and nonempty `via` link endpoint resolves to an entry,
  question or object. Every indexed check points to an existing EID.
  Each CHECKS row's CHECK_EVENTS line range resolves to the matching
  statement, date, checker and outcome. No mismatch was found.
- Every Stacks tag appearing in a RECORDS dependency is present in the
  supplied tag map. All local chapter/review statement/proof locators
  inspected have existing files and valid line ranges at the checked
  version. The sole pending review-file path was the final revision
  report described above.
- The six main independent-re-proof events agree with the three frozen
  reports, including their same-model disclosure and exact hashes.
  The hashes recomputed in this audit were:
  `7806c821a46b6247775b566fbe21c99bd6c5e3593f817ddf6da04212f56a89e6`,
  `1c880dbd96c5c4521c689e56a2080dad0d4f2fc5385d9b6c80574d40c6592533`,
  and `03275471319e66d4313700b5a171f3634cd2b1a220e5b1a8034c21a2eb95a697`.
  Each report explicitly records completion at its mathematical scope
  before manuscript comparison. Bibliographic pagination follow-up is
  not being relabelled as an additional independent proof.
- The whole-chapter expert/reader events point to the correct reports.
  The reader report discloses prior authorship of the Frobenius fragment
  and its dependence on the separate source-level Jiang review. Its
  events expressly avoid claiming an independent full source audit.
- Computation outcomes state that the outputs support bounded identities
  or explicit witnesses, and that the universal assertions are proved
  in the chapter. The inspected output files support that limited claim.
  No finite arithmetic run is advertised as a formal proof certificate.
- Jiang's recorded input is restricted to the stated separated,
  finite-type, finite-Tor-amplitude, Noetherian setting. Ordinary
  extraction and arbitrary-test enlargement are attributed to the
  additional arguments. The field and cusp dependencies retain
  Tonini--Zhang and Ben-Zvi--Nevins attribution and exact source locators.
- The 07KQ refutation event is limited to the missing-hypothesis item (4),
  gives the corrected statement ID, and does not say that all other
  conditional items of that source lemma are false. Its counterexample,
  corrected proof and finite computation locators match the actual
  review. The new erratum entries have the correct mathematical scope.
- Existing object and area identifiers are reused where appropriate.
  The new ordinary-stratification, infinitesimal-crystal and relative
  Frobenius-divided-module objects have definitions in the chapter.
  The two TODO rows concern future mathematical classification, not
  unfinished proof obligations in the delivered chapter.

## Outcome and limits

The records do not overstate the six frozen re-proofs as human,
different-model or formal verification. Their substantive mathematical
claims correspond to the completed proof reviews. The audit found a
real missed source reuse (0H82), several attribution/locator refinements,
and a remaining need to give computation/errata checkers concrete names.
These are actionable corrections; no additional paper theorem was
refuted by this metadata audit.

This is not a blanket sign-off on every future regenerated byte. The
final revision report and regenerated tables must account for the known
changes. I did not rerun the mathematical programs, inspect every PDF
page again, or undertake a fresh mathematical proof review in this pass.


## Follow-up amendments inspected during finalization

After the snapshot audit, I read the actual chapter diff through SHA256
`4d4c8599091f87d658e4a3d7c39d82a936ed37e6de5735bd6a4f60828f1325c0`.
The citation-based nilpotent-connectivity remark and both updated label
references are mathematically valid; the whole-chapter expert report
now records this additional targeted diff check. A single residual noun
“same lemma” was reported for editorial correction to “same remark”.

I also inspected regenerated records with RECORDS SHA256
`5e84ae88d2615af020aa79e8d0d6fe92c2e70522c7d7ffe5f8010560adcaa38b`.
They correctly give the classical comparison outside provenance, the
Jiang/Stacks derived input outside/known provenance, and the connectivity
remark known-source provenance. The qualified historical `also_at`
locators and the individualized first thirteen placement reasons/tag
lists are present. The two added source receipts and their 0H82 errata
are available for the final assembled ledgers.

Root reports that all five computation programs have now been rerun and
that its final revision report will document the runner and execution.
I have not represented those reruns as executions performed by this
reviewer. At the last generated-table read, the ordinary computation
rows still said “run workers”; the generator must be rerun after the
concrete runner-name edit. The final revision file was still pending
at that read. The two extracted-manuscript bridge credits and the
unit-specific writer attribution were also sent to root for final
metadata refinement. These remaining bookkeeping steps require no
additional mathematical reconstruction.
