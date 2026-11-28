#!/usr/bin/env python3
"""Rebuild this revision's unit records from the original attachment.

Usage: python programs/assemble_unit_records.py --input /path/to/input
The original attachment is an explicit reproducibility dependency. No
unchanged attachment file is copied into the return. The required historical
180 check rows are preserved byte-for-byte as the prefix of CHECK_EVENTS.tsv.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import re
from collections import defaultdict
from pathlib import Path


RUN = "STACKS_EXT_01_LIBRARY"
DATE = "2026-11-28"
MODEL = "GPT-6 Astra Pro at effort not exposed"
EVENT_COLUMNS = ["event_id", "statement_id", "date", "who", "type",
                 "outcome", "scope", "record_at"]
MAP_WORKERS = {
    "root_literature.tsv": "/root",
    "core_literature.tsv": "/root/independent_core",
    "frobenius_literature.tsv": "/root/independent_frobenius",
    "singular_literature.tsv": "/root/independent_singular",
}
BIB_ALIASES = {"BerthelotOgus": "BerthelotOgus1978"}
NEW_LABELS = {
    "remark-differential-operators",
    "remark-divided-power-comparison",
    "remark-completed-cech-literature",
    "remark-derived-de-rham-literature",
    "remark-cartier-versus-infinite-descent",
    "example-cartier-without-stratification",
    "theorem-smooth-lifted-frobenius",
    "remark-cohomological-and-pro-comparisons",
}

# Original change explanations, not copied from the attachment.
CHANGES = {
    "section-phantom": "Retained the Stacks chapter anchor and table-of-contents integration; no mathematical change.",
    "section-introduction": "Rewrote the contribution account to separate the supplied singular comparison from classical smooth, local-freeness, Frobenius, descent, and cuspidal results; made same-model checking explicit.",
    "section-stratifications": "Retained the local diagonal setup and added the EGA principal-parts provenance beside its definition.",
    "definition-diagonal-neighbourhoods": "Retained all orders and the nonseparated affine-chart convention; supplied exact EGA construction locators.",
    "definition-stratification": "Retained the ordinary identity and triple cocycle; credited Berthelot--Ogus and Berthelot's more general transitivity formalism.",
    "remark-differential-operators": "Added the exact differentially smooth operator/stratification theorem, principal-parts representability, and the characteristic-zero connection comparison; kept Hasse--Schmidt consequences affine-local and separate from crystal effectivity.",
    "section-crystals": "Retained the ordinary-site orientation and credited the original infinitesimal and stratifying sites.",
    "definition-infinitesimal-crystal": "Retained small/big tests, ordinary tensor pullbacks, and the distinction between coherent evaluation and flat values; supplied original site credit.",
    "remark-restriction": "Retained the restriction construction and concrete coherent nonflat constant coefficient; added classical lift-comparison provenance.",
    "lemma-test-enlargement": "Replaced compressed order comparisons by products of the actual receiving rings and finitely generated equalizers; retained arbitrary bases, modules, and tests. Distinguished Jiang's derived finite-type result and Liu's later related account.",
    "remark-divided-power-comparison": "Added separate ordinary, PD, hyper-PD, formal, and isocrystal conventions with exact hypotheses; retained quasi-nilpotence, formal Witt liftings, and the formal coefficient meaning in Bhatt--de Jong.",
    "remark-formally-smooth-comparison": "Expanded the local-lift construction to explain both sites and arbitrary modules without Noetherianity; credited the classical smooth theorem and the precise formal-smoothness lifting hypothesis.",
    "section-completed-descent": "Added SGA 1 and Vistoli provenance for ordinary descent, while keeping graph-completed exactness as its own proved assertion.",
    "lemma-completed-cech": "Retained the complete proof: flat completion, graph contraction after reduction, then finite nilpotent filtration for arbitrary coefficients. Added independent proof and exact finite sign checks.",
    "remark-completed-cech-literature": "Added precise comparison with Bhatt's split contraction and complete-flat-complex criterion; explained why neither is the same arbitrary-coefficient graph statement.",
    "proposition-coherent-target-faithfulness": "Retained arbitrary source and coherent target, nilpotent Nakayama without a prior finiteness premise, and local Krull-intersection detection; rechecked the entire proof.",
    "lemma-coherent-full-faithfulness": "Retained the ordinary Hom-equalizer proof and its naturality argument; rechecked finite-module completion and flat Hom base change. Kept provenance as an extraction from the supplied coherent proof.",
    "section-derived-input": "Retained cohomological grading and clarified that the descent categories have stable enhancements.",
    "remark-derived-comparison": "Made the exact enhanced equivalence, Jiang hypotheses, completed transition functors, evaluation compatibility, and supported/complete translation explicit; retained finite-type classical tests at this stage.",
    "remark-derived-de-rham-literature": "Added the exact characteristic-zero infinitesimal-cohomology and positive-characteristic lci PD comparisons, distinguishing cohomology from ordinary coefficient categories.",
    "remark-nilpotent-connectivity": "Retained the existing Stacks upper-bound and H^0 base-change applications rather than duplicating them as a new theorem; checked unbounded scope and the documented source-proof repairs.",
    "lemma-lift-stratification": "Expanded both finite and arbitrary-flat completed-lift calculations, discrete mapping-space coherence, and ordinary reduction; expressly avoided finite-level flatness for nonflat finite coefficients and arbitrary tensor/completion exchange.",
    "section-comparison": "Added exact prior smooth and derived comparison credits immediately before the unchanged singular comparison statements.",
    "theorem-coherent-comparison": "Retained all hypotheses and conclusions, with complete ordinary full faithfulness, derived lifting, connective H^0 extraction, arbitrary-test extension, and nonseparated gluing; added precise historical relation.",
    "remark-degree-zero": "Retained the warning that a coherent ordinary crystal need not be represented by a derived crystal discrete on every big test.",
    "theorem-flat-comparison": "Retained arbitrary-rank flat coefficients and all tests; rechecked nilpotent Tor-amplitude [0,0], the derived/ordinary inverse constructions, and finite locally free scope.",
    "section-field": "Credited Saavedra Rivano's earlier arbitrary-field local-freeness assertion and Berthelot--Ogus's later account; replaced the redundant algebraic-closure explanation by the cited known result and retained the exact Tonini--Zhang finite-presentation qualification.",
    "proposition-comparison-over-field": "Retained arbitrary fields, possibly singular schemes, and finite local freeness of all test values; explicitly used Saavedra Rivano's published local freeness together with the chapter's coherent and flat category comparisons.",
    "section-relative-frobenius": "Expanded the historical scope comparison: Katz/Gieseker finite rank, dos Santos's algebraically closed field, Berthelot arbitrary modules, and the chapter's nonsmooth extension.",
    "definition-frobenius-divided": "Retained relative twists over an arbitrary characteristic-p base and the ordinary pullback system; retained the separate module-theoretic definition of purity.",
    "theorem-frobenius-divided": "Retained the arbitrary-base/all-test proof, removed its unnecessary dependency on test enlargement, credited Ogus's kernel-pair identity, and separated pure descent from smooth predecessors.",
    "remark-cartier-versus-infinite-descent": "Added the exact one-level relative Cartier theorem and the distinction from infinitely divided systems and fixed-level PD operator algebras; credited the archival warning and relevant historical formulations.",
    "example-cartier-without-stratification": "Added the worked projective-line consequence: Cartier supplies the connection and two Frobenius divisions contradict the Picard degree. Clarified degree-two term; no priority claim for the phenomenon.",
    "example-relative-node": "Retained the relative source-linear splitting over every characteristic-p ring; added explicit nonreduced-base and nonflat fibre/rank explanations and independent finite splitting checks.",
    "theorem-smooth-lifted-frobenius": "Added a credited ordinary-crystal reformulation of Berthelot's smooth lifted theorem, retaining the nilpotent base ideal and chosen lifts; separately reconstructed before source/proof exposure by another same-model worker.",
    "section-universal-homeomorphisms": "Added coherent and finite-rank predecessors with their different geometric scope, including Bhatt's finite-rank h-descent theorem as reproduced with its proof by Langer and Zhang; retained the distinction from the chapter's arbitrary-module assertion.",
    "lemma-frobenius-divided-homeomorphism": "Retained the arbitrary-module inverse by local Frobenius factorization and nonquasicompact gluing; credited Esnault--Srinivas and compared Langer--Zhang at its finite-rank scope.",
    "lemma-stratifications-flat-homeomorphism": "Retained and independently reconstructed the four-coordinate compatibility needed to descend the entire stratification, with arbitrary quasi-coherent coefficients.",
    "proposition-cuspidal-comparison": "Retained the published Ben-Zvi--Nevins route, made its ordinary pro-object coefficient convention and pullback functor explicit, and separated its !-crystal theorem; rechecked cusp geometry and nonpurity for every prime.",
    "section-counterexamples": "Added Tonini--Zhang's prior nonfaithfulness example and explained the stronger finite-free geometry of the two supplied families.",
    "lemma-invisible-section": "Retained the all-tests natural section construction and its monic-basis detecting test; independently reconstructed it and checked a finite family of exact identities.",
    "example-nonnoetherian-nonfaithfulness": "Retained the rank-one automorphism over the square-zero non-Noetherian base and the finite-free complete-intersection geometry; added earlier-phenomenon credit and independent checks.",
    "example-noetherian-nonfaithfulness": "Retained the regular Noetherian base, noncoherent nonflat target, and all-tests invisible morphism; added the prior-example scope comparison and independent checks.",
    "example-characteristic-two-witness": "Retained the explicit smallest-characteristic specialization and involution; checked it as a specialization and finite certificate, not a separate new universal theorem.",
    "remark-cohomological-and-pro-comparisons": "Added exact smooth, singular, cohomological, pro-coherent, logarithmic, and derived-operator comparisons; retained source hypotheses, preprint versions, and Ogus's printed compatibility caveat.",
    "section-scope": "Rewrote the boundary discussion to distinguish established singular comparisons, classical results, and unasserted extensions; retained all supplied theorem scope and the two independent obstructions.",
}


def read_tsv(path: Path):
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def line_at(text: str, offset: int) -> int:
    return text.count("\n", 0, offset) + 1


def parse_units(text: str):
    matches = list(re.finditer(r"\\label\{([^}]+)\}", text))
    units = []
    for match in matches:
        label = match.group(1)
        kind = label.split("-", 1)[0]
        if kind == "section":
            command = "\\phantomsection" if label == "section-phantom" else "\\section{"
            start = text.rfind(command, 0, match.start())
            end = text.find("\n", match.end())
        else:
            start = text.rfind("\\begin{" + kind + "}", 0, match.start())
            closer = "\\end{" + kind + "}"
            end = text.index(closer, match.end()) + len(closer)
        if start < 0:
            raise ValueError(f"Cannot locate environment for {label}")
        proof_start = proof_end = None
        if kind != "section":
            cursor = end
            while cursor < len(text) and text[cursor].isspace():
                cursor += 1
            if text.startswith("\\begin{proof}", cursor):
                proof_start = cursor
                proof_end = text.index("\\end{proof}", cursor) + len("\\end{proof}")
        if kind in {"lemma", "proposition", "theorem"} and proof_start is None:
            raise ValueError(f"No immediate proof for {label}")
        units.append(dict(label=label, kind=kind, start=start, end=end,
                          proof_start=proof_start, proof_end=proof_end))
    for number, unit in enumerate(units):
        next_start = units[number + 1]["start"] if number + 1 < len(units) else text.find("\\input{chapters}")
        if next_start < 0:
            next_start = len(text)
        if unit["kind"] == "section":
            unit["end"] = next_start
        unit["context_end"] = next_start
        unit["statement_at"] = f"chapter/stratifications.tex:{line_at(text, unit['start'])}-{line_at(text, unit['end'] - 1)}"
        unit["proof_at"] = (f"chapter/stratifications.tex:{line_at(text, unit['proof_start'])}-{line_at(text, unit['proof_end'] - 1)}" if unit["proof_start"] is not None else "")
        if unit["kind"] == "example" and not unit["proof_at"]:
            # These examples include their complete arguments in the
            # example environment rather than in a separate proof block.
            unit["proof_at"] = unit["statement_at"]
        unit["body"] = text[unit["start"]:unit["proof_end"] or unit["end"]]
        unit["context"] = text[unit["start"]:next_start]
    return units


def citations(body: str):
    answer = []
    for match in re.finditer(r"\\cite(?:\[([^\]]*)\])?\{([^}]+)\}", body, re.S):
        for key in match.group(2).split(","):
            answer.append((key.strip(), " ".join((match.group(1) or "").split())))
    return answer


def bib_field(block: str, name: str) -> str:
    match = re.search(r"\b" + name + r"\s*=\s*", block, re.I)
    if not match:
        return ""
    cursor = match.end()
    if block[cursor:cursor + 1] == "{":
        depth, end = 1, cursor + 1
        while depth and end < len(block):
            depth += (block[end] == "{") - (block[end] == "}")
            end += 1
        value = block[cursor + 1:end - 1]
    elif block[cursor:cursor + 1] == '"':
        value = block[cursor + 1:block.index('"', cursor + 1)]
    else:
        value = block[cursor:].split(",", 1)[0]
    return " ".join(value.replace("{", "").replace("}", "").split())


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", type=Path, default=Path(__file__).resolve().parent.parent)
    args = parser.parse_args()
    source, output = args.input.resolve(), args.output.resolve()
    old_dir = source / "previous/STACKS_EXT_01_final"
    reviews = output / "reviews"
    for required in ["expert_reading_this_run.md", "reader_reading_this_run.md"]:
        if not (reviews / required).is_file():
            raise FileNotFoundError(f"Do not record an unevidenced full reading: {required}")
    old_records = [json.loads(row) for row in (old_dir / "RECORDS.jsonl").read_text().splitlines()]
    old_by_label = {row["label"]: row for row in old_records}
    old_units = read_tsv(old_dir / "UNITS.tsv")
    old_units_by_label = {row["chapter_unit"]: row for row in old_units}
    old_event_bytes = (old_dir / "CHECK_EVENTS.tsv").read_bytes()
    old_events = read_tsv(old_dir / "CHECK_EVENTS.tsv")
    assert len(old_records) == 38 and len(old_units) == 13 and len(old_events) == 180
    assert old_event_bytes.endswith(b"\n")
    assert list(old_events[0]) == EVENT_COLUMNS
    chapter = output / "chapter/stratifications.tex"
    text, chapter_hash = chapter.read_text(), sha(chapter)
    for report in ["expert_reading_this_run.md", "reader_reading_this_run.md"]:
        if chapter_hash not in (reviews / report).read_text():
            raise ValueError(f"The current chapter hash is not covered by {report}")
    units = parse_units(text)
    labels = {unit["label"] for unit in units}
    assert len(units) == 46 and labels - old_by_label.keys() == NEW_LABELS
    assert old_by_label.keys() <= labels and labels == CHANGES.keys()
    eid = {label: f"E:{'STACKS_EXT_01' if label in old_by_label else RUN}:{label}" for label in labels}

    tags = {}
    for line in (source / "stacks/tags/tags").read_text().splitlines():
        if line and not line.startswith("#") and "," in line:
            tag, label = line.split(",", 1)
            tags[label.strip()] = tag.strip()
    bib = (output / "chapter/stratifications.bib").read_text()
    bib_matches = list(re.finditer(r"@\w+\s*\{\s*([^,\s]+)\s*,", bib))
    bibliography = {}
    for i, match in enumerate(bib_matches):
        block = bib[match.end():bib_matches[i + 1].start() if i + 1 < len(bib_matches) else len(bib)]
        bibliography[match.group(1)] = {name: bib_field(block, name) for name in ("author", "title", "year")}

    literature = []
    original_source_rows = {}
    for filename, worker in MAP_WORKERS.items():
        for row_number, raw in enumerate(read_tsv(reviews / filename), 2):
            row = dict(raw)
            row["bibkey"] = BIB_ALIASES.get(row["bibkey"], row["bibkey"])
            row["map_at"] = f"reviews/{filename}:{row_number}"
            row["map_file"], row["worker"] = filename, worker
            row["units"] = {part.strip() for part in row["unit"].split(";")}
            row["source_evidence"] = [dict(worker=worker, map_file=filename,
                map_at=row["map_at"], notes=row["notes"])]
            source_id = f"{filename.split('_', 1)[0]}:{row_number - 1:03d}"
            original_source_rows[source_id] = row
            literature.append(row)
    merged_literature = output / "LITERATURE.tsv"
    if merged_literature.exists():
        stack_rows = {row["tag"]: (number, row) for number, row in
                      enumerate(read_tsv(reviews / "core_stacks_reads.tsv"), 2)}
        literature = []
        for row_number, raw in enumerate(read_tsv(merged_literature), 2):
            if raw["row_kind"] != "literature-relation":
                continue
            row = dict(raw)
            row["bibkey"] = BIB_ALIASES.get(row["bibkey"], row["bibkey"])
            row["map_at"] = f"LITERATURE.tsv:{row_number}"
            row["units"] = {row["unit"]}
            evidence = []
            for source_id in row["source_row_ids"].split(";"):
                source_id = source_id.strip()
                if source_id in original_source_rows:
                    evidence.extend(original_source_rows[source_id]["source_evidence"])
                elif source_id.startswith("core-stacks:"):
                    tag = source_id.split(":", 1)[1]
                    number, source_row = stack_rows[tag]
                    evidence.append(dict(worker="/root/independent_core",
                        map_file="core_literature.tsv",
                        map_at=f"reviews/core_stacks_reads.tsv:{number}",
                        notes=source_row["notes"]))
                elif source_id.startswith("root-errata:"):
                    evidence.append(dict(worker="/root", map_file="root_literature.tsv",
                        map_at="reviews/literature_errata_review_this_run.md ; LITERATURE_ERRATA.tsv",
                        notes=row["notes"] + " Source-erratum scope only; the valid neighboring theorem is not refuted."))
                elif source_id not in {"chapter-credit-audit", ""}:
                    raise ValueError(f"Unrecognized source receipt {source_id}")
            if not evidence:
                raise ValueError(f"No actual source-read receipt for {row['relation_id']}")
            row["source_evidence"] = evidence
            literature.append(row)

    current_events = []
    def event(event_id, label, kind, worker, scope, record, outcome="Checked at the stated scope; no unresolved mathematical correction."):
        current_events.append(dict(event_id=event_id,
            statement_id=eid.get(label, label), date=DATE,
            who=f"{MODEL}, run {RUN}, {worker}", type=kind,
            outcome=outcome, scope=scope, record_at=record))

    # These are 18 evidenced events of several types, not 18 source checks.
    for row in read_tsv(reviews / "core_check_events.tsv"):
        row = dict(row)
        row["date"] = DATE
        row["scope"] += " Dates here use Europe/Berlin; the underlying receipts retain 2026-11-27 UTC."
        current_events.append(row)
    for number, unit in enumerate(units, 1):
        location = unit["statement_at"] + (" ; " + unit["proof_at"] if unit["proof_at"] else "")
        event(f"SEL-EXPERT-{number:02d}", unit["label"], "targeted-proof-check", "/root/independent_core",
              f"Whole-source expert reading, all 46 units, followed by complete final editorial diff; {location}; final SHA256 {chapter_hash}. Exact primary-source verification is strongest on the core; other source scopes are limited as recorded.",
              "reviews/expert_reading_this_run.md ; reviews/expert_reading_receipt_this_run.json")
        event(f"SEL-READER-{number:02d}", unit["label"], "targeted-proof-check", "/root",
              f"Separate complete reading as a user of the Stacks project, all proofs and conventions, after substantive corrections; final editorial changes reread; {location}; SHA256 {chapter_hash}. Not another independent reconstruction.",
              "reviews/reader_reading_this_run.md")

    event("SEL-FROB-I-01", "theorem-frobenius-divided", "independent-re-proof", "/root/independent_frobenius",
          "Both equivalences, arbitrary characteristic-p base and quasi-coherent coefficients, small/big arbitrary tests, and pure descent; frozen 2026-11-27T23:27:59.955722Z before original proofs. Same-model separate worker.",
          "reviews/independent_frobenius_this_run.md")
    event("SEL-CARTIER-I-01", "example-cartier-without-stratification", "independent-re-proof", "/root/independent_frobenius",
          "Separate post-unblinding statement-only reconstruction of the projective-line example before seeing any proposed proof; not part of the earlier frozen Frobenius reconstruction. Uses the classical Cartier/Katz and Picard facts.",
          "reviews/frobenius_proof_and_source_audit.md ; reviews/frobenius_revision.tex")
    singular_labels = ["lemma-frobenius-divided-homeomorphism", "lemma-stratifications-flat-homeomorphism", "proposition-cuspidal-comparison", "lemma-invisible-section", "example-nonnoetherian-nonfaithfulness", "example-noetherian-nonfaithfulness"]
    for n, label in enumerate(singular_labels, 1):
        event(f"SEL-SING-I-{n:02d}", label, "independent-re-proof", "/root/independent_singular",
              "Statement-only reconstruction frozen 2026-11-27T23:26:50Z before original proofs; same-model separate worker. Imported general Frobenius/crystal and smooth comparison dependencies remain explicit, not independently reproved in this event.",
              "reviews/independent_cusps_counterexamples_this_run.md")
    event("SEL-LIFTED-I-01", "theorem-smooth-lifted-frobenius", "independent-re-proof", "/root/independent_singular",
          "Separate reconstruction frozen 2026-11-27T23:41:47Z before the relevant Berthelot proof and proposed worker proof; earlier general characteristic-p and singular material was already known. Same-model, not a different-model check.",
          "reviews/independent_lifted_frobenius_this_run.md")

    for n, label in enumerate(["theorem-frobenius-divided", "example-relative-node", "remark-cartier-versus-infinite-descent", "example-cartier-without-stratification", "theorem-smooth-lifted-frobenius"], 1):
        event(f"SEL-FROB-T-{n:02d}", label, "targeted-proof-check", "/root/independent_frobenius",
              "Complete assigned original proof or newly drafted unit checked at the hypotheses and source scopes itemized in the post-unblinding audit; no whole-chapter reading by this worker is claimed.",
              "reviews/frobenius_proof_and_source_audit.md ; reviews/frobenius_literature.tsv")
    for n, label in enumerate(["remark-differential-operators", "remark-divided-power-comparison", "remark-formally-smooth-comparison", "remark-cohomological-and-pro-comparisons"], 1):
        event(f"SEL-FROB-ROOT-{n:02d}", label, "targeted-proof-check", "/root/independent_frobenius",
              "Targeted check of the full proposed remark and its integrated source-sensitive corrections against the primary pages actually read; appended Yang/Jeffries paragraph in the cohomological remark is excluded from this worker's check.",
              "reviews/root_revision_targeted_frobenius.md")
    for n, label in enumerate(singular_labels + ["example-characteristic-two-witness", "proposition-comparison-over-field", "theorem-smooth-lifted-frobenius"], 1):
        event(f"SEL-SING-T-{n:02d}", label, "targeted-proof-check", "/root/independent_singular",
              "Complete assigned original proof or new lifted-Frobenius proof read after the independent freeze; source conventions and qualifications checked only as specified in the report. Characteristic-two case is a specialization, not another independent theorem.",
              "reviews/singular_post_unblinding_this_run.md ; reviews/singular_literature.tsv")

    for number, (label, scope) in enumerate([
        ("theorem-frobenius-divided", "108 cofinality cases, 1270 enumerated monomials, and 140 arbitrary-test nilpotence cases; exact finite arithmetic only."),
        ("example-relative-node", "8 source-linear relative-node splitting cases over F_p[epsilon]/epsilon^2, p=2,3,5,7 and n=1,2; exact finite arithmetic only."),
        ("remark-cartier-versus-infinite-descent", "5 supplementary affine derivative/annihilator checks; these illustrate the one-level distinction and do not certify the projective-line example or a universal theorem."),
    ], 1):
        event(f"SEL-FROB-C-{number:02d}", label, "computation-or-formal-certificate", "/root/independent_frobenius", scope,
              "checks/check_frobenius_independent.py ; checks/frobenius_independent_output.json ; reviews/frobenius_proof_and_source_audit.md", "All specified finite checks passed; not formal verification.")
    for number, (label, scope) in enumerate([
        ("lemma-invisible-section", "Same single certificate run: 8 primes 2 through 19, 32 level identities, 160 lift changes, 160 restriction compatibilities, and monic bases for specified finite thickenings."),
        ("example-nonnoetherian-nonfaithfulness", "Same single certificate run: negative-pole recurrence and square-zero inverse identities in the specified finite prime/exponent range; universal all-tests argument remains a proof dependency."),
        ("example-noetherian-nonfaithfulness", "Same single certificate run: monic-basis detection and finite level/lift/restriction identities; not a certificate for all nilpotent tests."),
        ("example-characteristic-two-witness", "The p=2 specialization of the same finite certificate, including nonzero basis coefficient and square-zero inverse; not a separate universal independent proof."),
        ("proposition-cuspidal-comparison", "8 explicit cusp ideal witnesses for primes 2,3,5,7,11,13,17,19; checks the nonpurity example only, not the full cuspidal categorical equivalence."),
    ], 1):
        event(f"SEL-SING-C-{number:02d}", label, "computation-or-formal-certificate", "/root/independent_singular", scope,
              "programs/singular_certificates_this_run.py ; certificates/singular_certificates_this_run.json ; reviews/singular_post_unblinding_this_run.md", "All specified finite checks passed; shared computation run, not formal verification.")

    literature_by_unit = {}
    credit_by_unit = {}
    for unit in units:
        label = unit["label"]
        selected = [row for row in literature if label in row["units"]]
        # Sharing a bibliography key does not identify the source statement
        # used by a unit. Never attach every result from an author's work to
        # an introduction or a contextual remark on that basis.
        literature_by_unit[label] = selected
        credits = []
        for row in selected:
            key = row["bibkey"]
            if key == "Stacks":
                name = "The Stacks Project"
            else:
                if key not in bibliography:
                    raise ValueError(f"Unknown literature bibliography key {key}")
                data = bibliography[key]
                name = f"{data['author'] or key}, {data['title']} ({data['year']})"
            relation = row["relation"] + (" (" + row["relation_detail"] + ")" if row.get("relation_detail") else "")
            item = f"{name}, {row['statement']}; locator: {row['printed_page']}: {relation}. {row['treatment']}"
            if item not in credits:
                credits.append(item)
        # These literal unit citations are bibliographic credit only. They
        # do not create an additional source-read/application event without
        # a precise per-unit literature-map row.
        for key, locator in citations(unit["body"]):
            if key not in bibliography:
                raise ValueError(f"Unknown chapter bibliography key {key}")
            data = bibliography[key]
            item = (f"Exact citation in this unit: {data['author'] or key}, "
                    f"{data['title']} ({data['year']}), {locator}.")
            if item not in credits:
                credits.append(item)
        credit_by_unit[label] = credits
        grouped = defaultdict(list)
        for row in selected:
            for evidence in row["source_evidence"]:
                grouped[evidence["map_file"]].append((row, evidence))
        for filename, pairs in grouped.items():
            slug = filename.split("_", 1)[0].upper()
            scopes, locators = [], []
            for row, evidence in pairs:
                scope = (f"{row.get('relation_id', row['map_at'])}: "
                         f"{row['bibkey']}, {row['statement']}, {row['printed_page']}; "
                         f"{row['relation']}; result IDs: {row.get('result_ids', '')}; "
                         f"read scope: {evidence['notes']}")
                if scope not in scopes:
                    scopes.append(scope)
                for locator in [row["map_at"], evidence["map_at"]]:
                    if locator not in locators:
                        locators.append(locator)
            event(f"SEL-LIT-{slug}-{label}", label, "used-and-rechecked", MAP_WORKERS[filename],
                  " ; ".join(scopes) + " This groups actual source/application reads; it is not an additional whole-proof or independent-reproof event.",
                  " ; ".join(locators))
    for n, row in enumerate(read_tsv(reviews / "core_stacks_reads.tsv"), 1):
        event(f"SEL-CORE-S-{n:02d}", "E:stacks:tag-" + row["tag"], "used-and-rechecked", "/root/independent_core",
              row["label"] + "; " + row["notes"] + " Receipt of exact source read; not a claim to reprove transitive dependencies.",
              f"reviews/core_stacks_reads.tsv:{n + 1} ; reviews/independent_core_this_run.md")
    root_stacks = reviews / "root_stacks_reads.tsv"
    if root_stacks.exists():
        for number, row in enumerate(read_tsv(root_stacks), 2):
            event("SEL-ROOT-STACKS-" + row["tag"],
                  "E:stacks:tag-" + row["tag"], "used-and-rechecked", "/root",
                  row["label"] + "; statement " + row["statement_lines"] +
                  ("; proof " + row["proof_lines"] if row["proof_lines"] else "; definition, no proof") +
                  "; " + row["scope"],
                  f"reviews/root_stacks_reads.tsv:{number} ; reviews/direct_stacks_coverage_this_run.md")
    if (reviews / "core_final_source_addendum.md").exists():
        event("SEL-CORE-SR-FINAL", f"E:{RUN}:SaavedraRivano1972-vi-1.2.1-local-freeness", "used-and-rechecked", "/root/independent_core",
              "Primary book VI Section 1.2.1, printed pp. 312-314: setup, ordinary stratification definition, local-freeness assertion and complete short proof read. Arbitrary field and locally finite type X; no smoothness or characteristic-zero assumption. The compressed Artinian reduction is supplied by algebraic-closure/closed-point reduction and faithfully flat descent. Section 1.2.2 was read for convention control, without asserting a modern End(1)=k conclusion. Post-unblinding source check, not independent discovery.",
              "reviews/core_final_source_addendum.md ; reviews/expert_reading_this_run.md")
        event("SEL-CORE-BHATT-HDESC-FINAL", f"E:{RUN}:LangerZhang2025-thm-2.2-bhatt-h-descent", "used-and-rechecked", "/root/independent_core",
              "Langer-Zhang Theorem 2.2, printed pp. 6-7: exact statement, attribution to Bhatt, complete reproduced proof, and preceding coefficient definition read. Scope is absolute Frobenius divided finite locally free sheaves on locally Noetherian F_p-schemes. The standalone unpublished Bhatt note and the proof's transitive derived h-descent/Frobenius inputs were not independently verified. Context only, not a proof dependency of the arbitrary-module homeomorphism lemma.",
              "reviews/core_final_source_addendum.md ; reviews/expert_reading_this_run.md")
    # These source atoms and the documented witness are outside the 46
    # chapter units. Refutation is limited to the stated preprint assertion.
    if (reviews / "literature_errata_review_this_run.md").exists():
        witness = f"E:{RUN}:counterexample-bhatt-de-jong-remark-3-9"
        disputed = f"E:{RUN}:BhattDeJong2011-rem-3.9"
        for suffix, worker, report in [
            ("ROOT", "/root", "reviews/literature_errata_review_this_run.md"),
            ("CORE", "/root/independent_core", "reviews/bhatt_de_jong_scope_check.md"),
        ]:
            event(f"SEL-BDJ-REFUTED-{suffix}", disputed, "refuted", worker,
                  "Only the unrestricted algebraic quasi-coherent coefficient reading of Remark 3.9, p. 9 of arXiv:1110.5001v1. X=Spec(Z_p), M=Q_p: every nilpotent-p test kills M, while algebraic de Rham H^0 is Q_p. Lemma 2.8 and the formal complete statement are unaffected; no claim about later versions.",
                  report, "The stated unrestricted natural coefficient correspondence is not faithful and cannot preserve the stated H^0.")
            event(f"SEL-BDJ-WITNESS-{suffix}", witness, "targeted-proof-check", worker,
                  "Complete explicit Q_p counterexample checked, including proper smooth identity morphism, unique relative connection, local nilpotence of p on tests, vanishing pullbacks, and nonzero algebraic H^0. Targeted check after the counterexample lead, not a claimed independently discovered theorem.",
                  report, "The explicit counterexample is valid at the precise cited version and scope.")
        event("SEL-LIT-ERR-OGUS", f"E:{RUN}:Ogus1975-site-paragraph-before-thm-4.6", "used-and-rechecked", "/root",
              "Printed p. 313, unnumbered site-definition paragraph immediately before Theorem 4.6: change the ambient open-subscheme variable from T to Y. Actual printed page visually inspected. This is a local textual correction; Theorem 4.6 is not refuted.",
              "reviews/literature_errata_review_this_run.md#ogus ; LITERATURE_ERRATA.tsv:2")
        event("SEL-LIT-ERR-NARVAEZ", f"E:{RUN}:NarvaezMacarro2009-cor-2.16-proof-graded-index", "used-and-rechecked", "/root",
              "Printed p. 3009, proof of Corollary 2.16: dualization of the finite-projective exact sequence uses gr_I^n P, not gr_I^(n-1) P. Published page and preprint checked. Local index typo only; the corollary remains valid.",
              "reviews/literature_errata_review_this_run.md#narvaez-macarro ; LITERATURE_ERRATA.tsv:3")
    optional_events = reviews / "index_statement_events.tsv"
    if optional_events.exists():
        rows = read_tsv(optional_events)
        assert not rows or list(rows[0]) == EVENT_COLUMNS
        current_events.extend(rows)

    all_ids = [r["event_id"] for r in old_events + current_events]
    assert len(all_ids) == len(set(all_ids)), "Duplicate check event ID"
    current_by_eid = defaultdict(list)
    for row in current_events:
        current_by_eid[row["statement_id"]].append(row["event_id"])

    current_writers = {
        **{label: "/root/independent_core" for label in ["lemma-test-enlargement", "remark-derived-comparison", "lemma-lift-stratification", "remark-completed-cech-literature", "remark-derived-de-rham-literature"]},
        **{label: "/root/independent_frobenius" for label in ["remark-cartier-versus-infinite-descent", "example-cartier-without-stratification", "theorem-smooth-lifted-frobenius"]},
        **{label: "/root/independent_singular" for label in ["section-field", "section-universal-homeomorphisms", "section-counterexamples"]},
    }
    known_new = {
        "remark-differential-operators": "Published EGA/Berthelot operator and smooth connection results; current-run synthesis, not new source theorems.",
        "remark-divided-power-comparison": "Published PD, formal and isocrystal comparisons; current-run scope exposition, not new comparison theorems.",
        "remark-completed-cech-literature": "Published Bhatt completion and contraction results; current-run relation to the supplied graph lemma.",
        "remark-derived-de-rham-literature": "Published Bhatt cohomological comparisons; current-run distinction of coefficient categories and hypotheses.",
        "remark-cartier-versus-infinite-descent": "Cartier's theorem as stated by Katz (1970), with Grothendieck's historical distinction and published PD operator conventions; current-run exposition.",
        "example-cartier-without-stratification": "Current-run worked consequence of classical Cartier/Katz comparison and the Picard group of the projective line; no novelty claim for the phenomenon.",
        "theorem-smooth-lifted-frobenius": "Berthelot (2012), Theorem 2.4, pp. 454-455, together with section 1.5 and the classical smooth infinitesimal comparison; current-run ordinary-crystal reformulation, not a new mixed-characteristic theorem.",
        "remark-cohomological-and-pro-comparisons": "Published cohomological, pro-coherent and logarithmic comparisons and explicitly identified later derived preprints; current-run scoped synthesis.",
    }
    extra_uses = {
        # Historical questions and smooth predecessors are credited in
        # literature, not misclassified as proof dependencies of the
        # singular comparison.
        "theorem-coherent-comparison": ["cite:Jiang"],
        "theorem-flat-comparison": ["cite:Jiang"],
        "proposition-comparison-over-field": ["cite:SaavedraRivano1972"],
        "proposition-cuspidal-comparison": ["cite:BenZviNevins"],
        "lemma-test-enlargement": ["definition-infinitesimal-crystal"],
        "lemma-lift-stratification": ["definition-stratification"],
    }
    records, unit_rows = [], []
    for unit in units:
        label = unit["label"]
        old = old_by_label.get(label, {})
        old_unit = old_units_by_label.get(label, {})
        uses = []
        for ref in re.findall(r"\\ref\{([^}]+)\}", unit["body"]):
            if ref in labels:
                uses.append(ref)
            elif ref in tags:
                uses.append("stacks:" + tags[ref])
            else:
                raise ValueError(f"Unresolved reference {ref}")
        uses += ["cite:" + key for key, _ in citations(unit["body"])]
        uses += extra_uses.get(label, [])
        uses = list(dict.fromkeys(uses))
        original_provenance = old.get("provenance", {})
        provenance = {
            "result": original_provenance.get("result", known_new.get(label, "Current-run exposition of the explicitly cited sources.")),
            "previous_writer": original_provenance.get("writer", ""),
            "writer": f"{MODEL}, run {RUN}, {current_writers.get(label, '/root')}; integration and final editing by /root",
            "recorded_by": f"{MODEL}, run {RUN}, /root/independent_core",
            "effort_note": "Current effort is not exposed. Prior result provenance is retained without inferring an unreported effort level. Recording and checking do not transfer result authorship.",
        }
        for key, value in original_provenance.items():
            if key not in {"result", "writer", "effort_note"}:
                provenance[key] = value
        if old.get("index_eid"):
            provenance["prior_source_index_eid"] = old["index_eid"]
        if old_unit.get("prior_check_events"):
            provenance["upstream_check_ids"] = [x.strip() for x in old_unit["prior_check_events"].split(";")]
        credit = ([old["credit"]] if old.get("credit") else [known_new[label]]) + credit_by_unit[label]
        old_checks = old.get("checks", [])
        assert all(item in all_ids for item in old_checks)
        new_checks = current_by_eid[eid[label]]
        record = dict(label=label, kind=unit["kind"], renders=old.get("renders", "new"),
            index_eid=eid[label], same_as=old.get("same_as", ""),
            credit=" ; ".join(credit), provenance=provenance, uses=uses,
            checks=list(dict.fromkeys(old_checks + new_checks)), status="checked", licence="CC0-1.0",
            statement_at=unit["statement_at"], proof_at=unit["proof_at"],
            prior_index_eid=old.get("index_eid", ""),
            historical_check_events=old_checks, current_check_events=new_checks,
            literature=[{key: row.get(key, "") for key in ["relation_id", "bibkey", "source_version", "statement", "printed_page", "relation", "relation_detail", "hypothesis_comparison", "conclusion_comparison", "treatment", "result_ids", "source_row_ids", "map_at"]} for row in literature_by_unit[label]],
            source_sha256=chapter_hash, date=DATE,
            recorded_by=f"{MODEL}, run {RUN}, /root/independent_core")
        records.append(record)
        unit_rows.append(dict(unit_label=label, index_eid=eid[label], kind=unit["kind"],
            paper_label=old.get("renders", "new"), renders=old.get("renders", "new"),
            statement_at=unit["statement_at"], proof_at=unit["proof_at"],
            prior_index_eid=old.get("index_eid", ""),
            prior_check_events=" ; ".join(old_checks),
            upstream_check_events=old_unit.get("prior_check_events", ""),
            current_check_events=" ; ".join(new_checks), change_at=f"CHANGES.md#{label}"))
    for previous in old_units:
        match = next(row for row in unit_rows if row["unit_label"] == previous["chapter_unit"])
        assert match["paper_label"] == previous["paper_label"]
        assert match["prior_index_eid"] == previous["index_eid"]

    (output / "RECORDS.jsonl").write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in records))
    with (output / "UNITS.tsv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(unit_rows[0]), delimiter="\t", lineterminator="\n")
        writer.writeheader(); writer.writerows(unit_rows)
    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(buffer, fieldnames=EVENT_COLUMNS, delimiter="\t", lineterminator="\n")
    writer.writerows(current_events)
    (output / "CHECK_EVENTS.tsv").write_bytes(old_event_bytes + buffer.getvalue().encode())
    assert (output / "CHECK_EVENTS.tsv").read_bytes()[:len(old_event_bytes)] == old_event_bytes

    changes = ["# Unit-by-unit changes in STACKS_EXT_01_LIBRARY", "",
        f"Recorded {DATE}, Europe/Berlin, by {MODEL}, `/root/independent_core`.", "",
        "All 38 original labelled units are retained. Eight units are added. The original thirteen paper-to-chapter mappings remain present in UNITS.tsv. No original mathematical result is refuted or narrowed. Existing paper result identifiers and authorship remain separate from chapter IDs and current recording/checking.", "",
        f"Final chapter SHA-256: `{chapter_hash}`.", "",
        "Historical check history: the original 180 rows, including their original IDs, dates, types, scopes, and paths, are retained byte-for-byte. Their relative record paths refer to the original attached return, not to similarly named files in this revision. They are historical evidence, not new checks of the revised text. Current events use 28 November 2026 in Europe/Berlin; their original UTC receipt timestamps remain in the review files.", "",
        "Reproduce these records with `python programs/assemble_unit_records.py --input /path/to/original/input`. The original attachment is a required dependency; no unchanged attachment copies are bundled. The assembler recomputes source line locators, checks all retained mappings and IDs, and refuses to record missing full-reading reports.", ""]
    for unit, record in zip(units, records):
        label = unit["label"]
        changes += [f"## {label}", "", f"**{'Retained' if label in old_by_label else 'Added'} unit.** `{record['index_eid']}`. Location: `{record['statement_at']}`." + (f" Proof: `{record['proof_at']}`." if record["proof_at"] else ""), "", CHANGES[label], ""]
        if record["renders"] != "new":
            changes += [f"Original paper mapping: `{record['renders']}`; prior source/result index identifier: `{record['prior_index_eid']}`. The result provenance in RECORDS.jsonl is retained separately from current exposition.", ""]
        if credit_by_unit[label]:
            changes += ["**Reason and source comparison.** " + " ".join(credit_by_unit[label]), ""]
        elif record["uses"]:
            changes += ["**Dependencies retained or rechecked.** " + "; ".join(f"`{item}`" for item in record["uses"]) + ". No outside priority claim is made for this unchanged convention or proof step.", ""]
        else:
            changes += ["This is organizational or explanatory text; no additional external theorem is asserted by this unit.", ""]
        changes += ["**Current evidence.** " + ", ".join(f"`{item}`" for item in record["current_check_events"]) + ". Exact scopes are in CHECK_EVENTS.tsv; historical events remain separately identified.", ""]
    (output / "CHANGES.md").write_text("\n".join(changes))
    receipt = dict(date=DATE, timezone="Europe/Berlin", recorded_by=f"{MODEL}, run {RUN}",
        chapter_sha256=chapter_hash, chapter_lines=len(text.splitlines()), unit_count=len(units),
        retained_units=len(old_records), added_units=len(NEW_LABELS), original_paper_mappings=len(old_units),
        historical_check_rows=len(old_events), appended_check_rows=len(current_events),
        total_check_rows=len(old_events) + len(current_events),
        historical_check_prefix_sha256=hashlib.sha256(old_event_bytes).hexdigest(),
        historical_check_prefix_bytes=len(old_event_bytes), preserved_historical_prefix=True,
        literature_input="LITERATURE.tsv" if merged_literature.exists() else "Four worker literature maps",
        merged_literature_sha256=sha(merged_literature) if merged_literature.exists() else "",
        original_inputs={name:sha(old_dir / name) for name in ["RECORDS.jsonl", "UNITS.tsv", "CHECK_EVENTS.tsv"]},
        outputs={name:sha(output / name) for name in ["RECORDS.jsonl", "UNITS.tsv", "CHECK_EVENTS.tsv", "CHANGES.md"]},
        assembler_sha256=sha(Path(__file__).resolve()),
        limitation="Historical source files are dependencies from the original attachment. Source/application events retain actual read scopes; finite checks are not universal or formal proof certificates.")
    (reviews / "unit_record_assembly_receipt.json").write_text(json.dumps(receipt, indent=2) + "\n")
    print(json.dumps({key: receipt[key] for key in ["unit_count", "retained_units", "added_units", "original_paper_mappings", "historical_check_rows", "appended_check_rows", "total_check_rows", "preserved_historical_prefix", "chapter_sha256"]}, indent=2))


if __name__ == "__main__":
    main()
