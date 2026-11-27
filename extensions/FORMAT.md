<!-- The specification as given to the runs that write extension chapters; "you" is the writing run, and "the attached" files are those of its packet. -->

# An extension chapter of the AI-integrated Stacks project: the format (version 0.3, 27 November 2026)

The AI-integrated Stacks project (https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts) is an unofficial
edition of the Stacks project. It keeps three layers apart:

1. the Stacks project's own text, and its translations, unchanged;
2. suggested corrections to that text, shown beside it, never written into it;
3. suggested additions: chapters and units written by AI, marked as such.

An extension chapter belongs to layer 3. It never changes a Stacks statement or proof.

## 1. The chapter

- One LaTeX file in the Stacks project's conventions: read `stacks/documentation/rules` and follow the chapters
  themselves (environments, `\label{<type>-<name>}`, section structure, the phantom section, the way proofs and
  references are written). The chapter is added to `stacks/chapters.tex` beside the chapter it extends, and it builds
  with the Stacks project's own `Makefile`.
- Its units are definitions, lemmas, propositions, theorems, examples, remarks and sections, as the Stacks project makes
  units. Every unit has one label. Every lemma, proposition and theorem has a complete proof in sentences, in a
  `proof` environment.
- The chapter is our own text, written in our words. A Stacks result is cited, never copied: the chapter quotes no
  Stacks statement or proof.

## 2. Citing

- **A Stacks result** is cited by its label, `\ref{<chapter>-<label>}`, after you have read it in the attached source
  and confirmed that it says what you use; its tag (from `stacks/tags/tags`) goes into `RECORDS.jsonl`.
- **A result of this chapter** is cited by `\ref{<label>}`.
- **A published result outside the Stacks project** is cited with `\cite[<statement number, page>]{<key>}` after you
  have read it in the attached source; the key is in the chapter's own bibliography file, `<chapter>.bib`, so that the
  Stacks project's `my.bib` stays unchanged.
- **A unit the Stacks project already proves** is not written again: its record carries `same_as` with the Stacks tag,
  and the chapter cites it where it is used.
- **The library.** The attached `library/` holds the big works of our reference library on the chapter's topics, with a
  catalogue. It is reading material, and it is not the limit of what you may read: any published source you can reach
  may be read and cited. Where a work proves a result the chapter states or uses more rigorously, more generally, or
  first, the chapter cites it there, with its statement number and page, credits it to its authors, and develops its own
  treatment from it. Where a classical result is a special case of a chapter result, or the chapter's result is a case
  of a published one, the chapter says so beside the statement and gives the exact relation. The chapter cites these
  works and never copies them.

## 3. Tags

The chapter mints no tags. Tags are given later, by script, after deduplication, in the edition's own namespace; they
are never taken from the Stacks project's sequence.

## 4. The records: `RECORDS.jsonl`

One JSON object per line, one line per unit of the paper and per unit the chapter adds:

| Field | What it holds |
|---|---|
| `label` | the unit's label in the chapter (empty for a unit the Stacks project already proves) |
| `kind` | definition, lemma, proposition, theorem, example, remark, section |
| `renders` | the paper's statement label it renders, or `new` for a unit written for the chapter (a bridging lemma) |
| `index_eid` | the index entry of that statement (from `ours/index/ENTRIES.tsv`), when there is one |
| `same_as` | the Stacks tag of a unit the Stacks project already proves, else empty |
| `credit` | who stated, asked, conjectured or proved what, each with its locator (archive cote and sheet; author, work, statement number and page), including the published results the unit generalizes, specializes or reproves |
| `provenance` | the model that produced the result, with its effort and run, and the model that wrote this unit, with its effort and run |
| `uses` | the Stacks tags (`stacks:<TAG>`), the chapter labels and the outside citations its proof uses |
| `checks` | the ids of its check events in `CHECK_EVENTS.tsv` |
| `status` | `checked` (a targeted proof check, an independent re-proof or a certificate, none refuting); `refuted`, with the label of the refined unit |
| `licence` | `CC0-1.0` |

## 5. Corrections found on the way

An error found in the attached Stacks text is recorded in `STACKS_ERRATA.tsv` (tag, label, file and line, the printed
text, the proposed text, the reason) and is not fixed in the Stacks files.

## 6. Licence

The chapter is our own text and is dedicated to the public domain under CC0 1.0; a comment at the top of the file says
so. Because it quotes no Stacks text, that dedication covers all of it. The Stacks project's files keep their own
licence, the GNU Free Documentation License.
