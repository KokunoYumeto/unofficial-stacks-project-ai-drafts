#!/usr/bin/env python3
"""Rebuild the six index tables from the final, independently owned records.

No network, source PDFs, or external work directory is needed. index_seed.json
contains index metadata captured from the supplied index and Stacks labels.
This is an assembly/consistency check, not a mathematical proof checker.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
from collections import Counter, defaultdict
from pathlib import Path


HEADERS = {
    "ENTRIES": "eid kind statement_at also_at run_ids proof_at questions objects provenance recorded_by date".split(),
    "LINKS": "a kind b via map written_at recorded_by date".split(),
    "CHECKS": "eid date who type scope found record_at recorded_by".split(),
    "QUESTIONS": "qid question parent objects asked_at recorded_by date".split(),
    "OBJECTS": "oid name also_written_as defined_at recorded_by date".split(),
    "TODO": "action target owner why recorded_by date".split(),
}
ENTRY_KINDS = set("theorem proposition lemma corollary computation counterexample construction conjecture claim".split())
LINK_KINDS = set("rests_on conditional_on same special_case_of generalizes sharpens settles partly_settles refutes reduces_to".split())
CHECK_KINDS = set("targeted-proof-check independent-re-proof computation-or-formal-certificate used-and-rechecked carried-without-fault refuted other".split())
TYPE_MAP = {
    "targeted proof check": "targeted-proof-check",
    "independent re-proof": "independent-re-proof",
    "computation or formal certificate": "computation-or-formal-certificate",
    "used and rechecked in this run": "used-and-rechecked",
    "carried without fault": "carried-without-fault",
}
SOURCE_TABLES = {
    "root": "reviews/root_literature.tsv", "core": "reviews/core_literature.tsv",
    "frobenius": "reviews/frobenius_literature.tsv", "singular": "reviews/singular_literature.tsv",
}
BASE_Q = "Q:area-padic-crystalline"
Q_BROAD = "Q:comparison-methods-for-infinitesimal-geometry"
Q_ORD = "Q:comparison-arbitrary-coefficients"
Q_COH = "Q:grothendieck-cote6-qualified-comparison"
Q_WEAK = "Q:comparison-weaker-base-hypotheses"
Q_FROB = "Q:frobenius-and-infinitesimal-descent"
Q_CONN = "Q:connections-and-ordinary-stratifications"
Q_PD = "Q:ordinary-and-divided-power-comparisons"
Q_DIFF = "Q:differential-operators-and-stratifications"
Q_PRO = "Q:derived-and-pro-stratification-comparisons"
Q_COHOM = "Q:cohomology-of-infinitesimal-sites"
Q_CECH = "Q:completed-descent-for-infinitesimal-tests"
Q_SITE = "Q:comparison-of-infinitesimal-test-categories"
Q_HOME = "Q:invariance-under-universal-homeomorphisms"
Q_FAITH = "Q:faithfulness-of-ordinary-restriction"
Q_FREE = "Q:local-freeness-of-stratified-coefficients"
O_STR = "O:ordinary-stratification"
O_CRYS = "O:infinitesimal-crystal"
O_FROB = "O:relative-frobenius-divided-module"
INLINE_PROOFS = {
    "remark-restriction", "remark-formally-smooth-comparison", "remark-derived-comparison",
    "remark-nilpotent-connectivity", "remark-degree-zero", "example-relative-node",
    "example-nonnoetherian-nonfaithfulness", "example-noetherian-nonfaithfulness",
    "example-characteristic-two-witness",
}


def read_tsv(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def joined(items):
    return " ; ".join(dict.fromkeys(x for x in items if x))


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def safe_kind(kind, label=""):
    k = kind.lower()
    if k in ENTRY_KINDS:
        return k
    if k in {"definition", "section", "construction"}:
        return "construction"
    if k == "example":
        return "counterexample" if any(x in label for x in ["nonfaithfulness", "characteristic-two", "without-stratification"]) else "construction"
    return "claim"


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = ap.parse_args()
    root = args.root.resolve()
    seed = json.loads((root / "programs/index_seed.json").read_text(encoding="utf-8"))
    outside = json.loads((root / "reviews/outside_results.json").read_text(encoding="utf-8"))
    units_list = read_tsv(root / "UNITS.tsv")
    units = {x["unit_label"]: x for x in units_list}
    records = {r["label"]: r for r in map(json.loads, (root / "RECORDS.jsonl").read_text(encoding="utf-8").splitlines())}
    events = read_tsv(root / "CHECK_EVENTS.tsv")
    literature = read_tsv(root / "LITERATURE.tsv")
    for table in [events, literature, units_list]:
        assert all("\n" not in v and "\r" not in v for row in table for v in row.values()), "multiline TSV cell would invalidate line addresses"
    date, who, run = seed["date"], seed["recorded_by"], seed["run_id"]
    rows = {k: [] for k in HEADERS}
    entries, questions, objects = {}, {}, {}
    relation_links = defaultdict(list)
    link_lookup = {}
    event_rows = {x["event_id"]: i for i, x in enumerate(events, 2)}
    eid_to_label = {u["index_eid"]: lab for lab, u in units.items()}
    external_existing = seed["external_existing_entries"]
    emitted_external = set()
    omitted_dependencies = []
    historical = seed["historical_checks_receipt"]
    event_prefix = (root / "CHECK_EVENTS.tsv").read_bytes()[:historical["byte_length"]]
    assert hashlib.sha256(event_prefix).hexdigest() == historical["sha256"], "historical CHECK_EVENTS prefix changed"

    def addr(label, proof=False):
        return units[label]["proof_at" if proof else "statement_at"]

    def add_entry(**kw):
        row = {k: kw.get(k, "") for k in HEADERS["ENTRIES"]}
        row.update(recorded_by=who, date=date)
        if row["eid"] in entries:
            raise ValueError("duplicate entry: " + row["eid"])
        entries[row["eid"]] = row
        return row

    def add_question(qid, question, objects_=(), parent=BASE_Q, asked_at=""):
        questions[qid] = dict(qid=qid, question=question, parent=parent,
                              objects=joined(objects_), asked_at=asked_at or addr("section-scope"),
                              recorded_by=who, date=date)

    def add_object(oid, name, aliases, defined_at):
        objects[oid] = dict(oid=oid, name=name, also_written_as=aliases,
                            defined_at=defined_at, recorded_by=who, date=date)

    # Existing identities are reused; current chapter addresses replace stale
    # addresses only in this run's copied question/object metadata.
    for q in seed["existing_questions"]:
        q = dict(q)
        q.update(recorded_by=who, date=date)
        if q["asked_at"].startswith("chapter/"):
            q["asked_at"] = addr("section-scope")
        questions[q["qid"]] = q
    for o in seed["existing_objects"]:
        o = dict(o)
        o.update(recorded_by=who, date=date)
        if o["oid"] == O_STR:
            o["defined_at"] = addr("definition-stratification")
        elif o["oid"] == O_CRYS:
            o["defined_at"] = addr("definition-infinitesimal-crystal")
        elif o["oid"] == O_FROB:
            o["defined_at"] = addr("definition-frobenius-divided")
        objects[o["oid"]] = o
    object_map = {o["oid"]: o for o in seed["object_map"]}
    for oid in ["O:divided-powers", "O:topoi", "O:picard-scheme", "O:etale-cohomology"]:
        o = object_map[oid]
        add_object(oid, o["name"], o["also_written_as"], "cite: supplied ours/index/OBJECT_MAP.tsv, " + oid)
    for oid, name, aliases, lab in [
        ("O:differential-operators", "sheaf of relative differential operators", "D_X/S ; D^(m) ; Diff", "remark-differential-operators"),
        ("O:integrable-connection", "integrable relative connection", "nabla ; zero p-curvature connection ; MIC", "remark-cartier-versus-infinite-descent"),
        ("O:pro-coherent-module", "pro-coherent module", "Pro(Coh(X)) ; induced stratified pro-module", "remark-cohomological-and-pro-comparisons"),
        ("O:derived-differential-operators", "derived ring of differential operators", "D_{X/S} ; derived infinitesimal groupoid", "remark-derived-comparison"),
        ("O:formal-de-rham-complex", "formal and completed de Rham complexes", "completed de Rham complex ; formal de Rham complex", "remark-derived-de-rham-literature"),
        ("O:completed-cech-complex", "completed Cech complex", "completed Amitsur complex ; inverse-limit Cech complex", "lemma-completed-cech"),
    ]:
        add_object(oid, name, aliases, addr(lab))
    qspec = [
        (Q_BROAD, "Which comparison constructions relate infinitesimal geometry, crystals, stratifications, differential operators and de Rham theories, and under what hypotheses?", [O_CRYS, O_STR, "O:descent"], "section-introduction"),
        (Q_FROB, "How can relative Frobenius, its divisions and its kernel pairs describe infinitesimal, stratified or differential-operator constructions, for which bases and coefficients?", [O_FROB, O_CRYS, O_STR, "O:differential-operators"], "section-relative-frobenius"),
        (Q_CONN, "How does an integrable connection, including one of zero p-curvature, compare with an ordinary stratification or an infinite sequence of Frobenius descents?", ["O:integrable-connection", O_STR, O_FROB], "remark-cartier-versus-infinite-descent"),
        (Q_PD, "Which hypotheses and nilpotence conditions distinguish ordinary and divided-power crystal, stratification and connection comparisons?", ["O:divided-powers", O_CRYS, O_STR, "O:integrable-connection"], "remark-divided-power-comparison"),
        (Q_DIFF, "Under which geometric hypotheses do ordinary or divided-power stratifications correspond to modules over the relevant sheaves of differential operators?", [O_STR, "O:differential-operators", "O:divided-powers"], "remark-differential-operators"),
        (Q_PRO, "How do derived or pro-coherent coefficient categories compare with infinitesimal and stratified descriptions, and what additional hypotheses permit passage to ordinary coefficients?", ["O:derived-differential-operators", "O:pro-coherent-module", O_CRYS, O_STR], "remark-derived-comparison"),
        (Q_COHOM, "Under which hypotheses is infinitesimal or crystalline cohomology computed by a de Rham or formal de Rham complex?", ["O:crystalline-cohomology", "O:formal-de-rham-complex"], "remark-cohomological-and-pro-comparisons"),
        (Q_CECH, "Which contractions, finiteness, flatness or completeness hypotheses make Cech descent and its completed versions effective?", ["O:descent", "O:completed-cech-complex"], "section-completed-descent"),
        (Q_SITE, "How do choices of infinitesimal tests and topology affect crystal and stratification comparison?", [O_CRYS, O_STR, "O:topoi"], "definition-infinitesimal-crystal"),
        (Q_HOME, "Which infinitesimal, Frobenius-divided, stratified or differential-operator coefficient categories are invariant under the stated universal homeomorphisms?", [O_FROB, O_STR, "O:differential-operators", "O:descent"], "section-universal-homeomorphisms"),
        (Q_FAITH, "How can restriction from infinitesimal crystals to ordinary stratifications fail to be faithful as geometric and coefficient hypotheses vary?", [O_CRYS, O_STR], "section-counterexamples"),
        (Q_FREE, "Under which field, geometry and finiteness hypotheses are coherent infinitesimal-crystal or ordinary-stratification coefficients locally free?", [O_CRYS, O_STR], "section-field"),
    ]
    for qid, text, oids, lab in qspec:
        add_question(qid, text, oids, asked_at=addr(lab))

    def unit_q(label):
        if label == "section-phantom": return []
        if "cohomological" in label: return [Q_COHOM, Q_PRO]
        if "differential-operators" in label: return [Q_DIFF]
        if "divided-power" in label: return [Q_PD]
        if "cartier" in label: return [Q_CONN, Q_FROB]
        if "derived" in label or "nilpotent-connectivity" in label or "degree-zero" in label: return [Q_PRO]
        if "completed" in label: return [Q_CECH]
        if "homeomorphism" in label or "cuspidal" in label: return [Q_HOME, Q_ORD]
        if "frobenius" in label or "relative-node" in label: return [Q_FROB, Q_ORD]
        if "nonnoetherian" in label: return [Q_WEAK, Q_FAITH]
        if "nonfaithfulness" in label or "invisible" in label or "counterexamples" in label or "characteristic-two" in label: return [Q_ORD, Q_WEAK, Q_FAITH]
        if "test-enlargement" in label: return [Q_SITE, Q_COH]
        if label in {"proposition-comparison-over-field", "section-field"}: return [Q_FREE, Q_COH]
        if "coherent" in label or "flat-comparison" in label or "comparison-over-field" in label or "lift-stratification" in label: return [Q_COH, Q_ORD]
        if label == "section-scope": return [Q_COH, Q_ORD, Q_WEAK]
        if label in {"section-introduction", "section-comparison"}: return [Q_BROAD, Q_COH, Q_ORD]
        if "formally-smooth" in label: return [Q_ORD, Q_SITE]
        if "crystal" in label or "restriction" in label or "stratification" in label or "diagonal" in label: return [Q_SITE, Q_ORD]
        return [Q_BROAD]

    def q_objects(qids):
        return joined(o for q in qids for o in questions[q]["objects"].split(" ; ") if o)

    paper_map = {x["chapter_label"]: x for x in seed["paper_alignment"]}
    old_labels = set(seed["original_chapter_labels"])
    for label, u in units.items():
        prior = seed["prior_chapter_entries"].get(label, {})
        qids = unit_q(label)
        provenance = prior.get("provenance", "ours: STACKS_EXT_01 (GPT-6 Astra Pro at effort not exposed)" if label in old_labels else "")
        provenance = joined([provenance, f"ours: {run} (GPT-6 Astra Pro at effort not exposed)"])
        also = []
        if label in paper_map:
            old = external_existing[paper_map[label]["paper_eid"]]
            also.append("cite: original paper, " + old["statement_at"])
        if prior.get("statement_at"):
            also.append("cite: supplied prior return STACKS_EXT_01, " + prior["statement_at"])
        add_entry(eid=u["index_eid"], kind=safe_kind(u["kind"], label),
                  statement_at=u["statement_at"], also_at=joined(also),
                  run_ids=joined((["STACKS_EXT_01:" + label] if label in old_labels else []) + [run + ":" + label]),
                  proof_at=u["proof_at"] or (u["statement_at"] if label in INLINE_PROOFS else ""),
                  questions=joined(qids), objects=q_objects(qids), provenance=provenance)

    # Citations in this inventory are addresses, not copied theorem statements.
    outside_atoms = {x["id"]: x for x in outside["results"]}
    lifted_sources = [
        f"E:{run}:Berthelot2012-thm-2.4",
        f"E:{run}:BerthelotOgus1978-prop-2.11",
    ]
    entries[units["theorem-smooth-lifted-frobenius"]["index_eid"]]["provenance"] = joined(
        "known: " + outside_atoms[eid]["citation"] for eid in lifted_sources)
    for eid, atom in outside_atoms.items():
        if eid.startswith("E:stacks:"):
            continue
        citation = atom["citation"]
        is_erratum = any(s in eid for s in ["BhattDeJong2011-rem-3.9", "Ogus1975-site-paragraph", "NarvaezMacarro2009-cor-2.16-proof"])
        add_entry(eid=eid, kind=safe_kind(atom.get("kind", "claim"), eid),
                  statement_at="cite: " + citation,
                  also_at=("cite: " + atom["source_url"] + ", " + atom.get("printed_page", "")) if atom.get("source_url") else "",
                  run_ids=run + ":" + eid.split(":" , 2)[2],
                  provenance=("outside: " if is_erratum else "known: ") + citation)

    tags = set(seed["stacks"])
    tags.update(e["statement_id"].removeprefix("E:stacks:tag-") for e in events if e["statement_id"].startswith("E:stacks:tag-"))
    tags.update(x.removeprefix("E:stacks:tag-") for x in outside_atoms if x.startswith("E:stacks:tag-"))
    for tag in sorted(tags):
        m = seed["stacks"].get(tag)
        if m is None:
            raise ValueError("Stacks metadata missing in seed: " + tag)
        k = safe_kind(m["kind"], m["label"])
        add_entry(eid=m["id"], kind=k, statement_at="cite: " + m["citation"],
                  proof_at=("cite: " + m["citation"] + ", proof") if k in {"lemma", "theorem", "proposition", "corollary"} else "",
                  provenance="known: The Stacks Project")

    # A source erratum witness is a documentation result, not a chapter label.
    report = root / "reviews/literature_errata_review_this_run.md"
    report_lines = report.read_text(encoding="utf-8").splitlines()
    start = next(i for i, s in enumerate(report_lines, 1) if s.strip() == "## Bhatt and de Jong")
    stop = next((i - 1 for i, s in enumerate(report_lines, 1) if i > start and s.startswith("## ")), len(report_lines))
    witness_addr = f"reviews/literature_errata_review_this_run.md:{start}-{stop}"
    witness = f"E:{run}:counterexample-bhatt-de-jong-remark-3-9"
    other_report = root / "reviews/bhatt_de_jong_scope_check.md"
    add_entry(eid=witness, kind="counterexample", statement_at=witness_addr, proof_at=witness_addr,
              also_at=f"reviews/bhatt_de_jong_scope_check.md:1-{len(other_report.read_text(encoding='utf-8').splitlines())}",
              run_ids=run + ":counterexample-bhatt-de-jong-remark-3-9",
              questions=Q_PD, objects=joined([O_CRYS, "O:divided-powers", "O:integrable-connection"]),
              provenance=f"ours: {run} (GPT-6 Astra Pro at effort not exposed)")

    def add_link(a, kind, b, mapping, written_at, via="", relation_id=""):
        row = dict(a=a, kind=kind, b=b, via=via, map=mapping, written_at=written_at, recorded_by=who, date=date)
        key = tuple(row[k] for k in HEADERS["LINKS"])
        if key not in link_lookup:
            rows["LINKS"].append(row)
            link_lookup[key] = len(rows["LINKS"]) + 1
        if relation_id and link_lookup[key] not in relation_links[relation_id]:
            relation_links[relation_id].append(link_lookup[key])

    for pair in seed["paper_alignment"]:
        add_link(units[pair["chapter_label"]]["index_eid"], "same", pair["paper_eid"], pair["map"],
                 "read: reviews/index_statement_alignment.md:1-" + str(len((root / "reviews/index_statement_alignment.md").read_text().splitlines()))
                 + f" ; CHECK_EVENTS.tsv:{event_rows[pair['event_id']]}-{event_rows[pair['event_id']]}")

    # Proof dependencies are taken from proof-bearing units. Merely mentioning
    # a result in an introduction, definition or contextual remark is not
    # silently converted to a rests_on link.
    stack_by_label = {m["label"]: m["id"] for m in seed["stacks"].values()}
    for label, rec in records.items():
        is_proof = bool(units[label]["proof_at"]) or label in INLINE_PROOFS
        for dep in rec["uses"]:
            if dep.startswith("cite:"): continue  # exact atomic relations below
            target = units[dep]["index_eid"] if dep in units else "E:stacks:tag-" + dep[7:] if dep.startswith("stacks:") else None
            if not target: raise ValueError("unresolved record dependency: " + dep)
            if is_proof:
                add_link(units[label]["index_eid"], "rests_on", target,
                         "Uses the referenced statement or construction with the hypotheses specified at this occurrence.",
                         units[label]["proof_at"] or units[label]["statement_at"])
            elif dep.startswith("stacks:"):
                qid = Q_PD if dep == "stacks:07IS" else (unit_q(label) or [Q_BROAD])[0]
                mapping = "This source is cited for the construction or convention discussed in the unit. The shared-question edges record that context; no proof dependence or equivalence between the whole unit and source is asserted."
                add_link(units[label]["index_eid"], "partly_settles", qid, mapping, "read: " + units[label]["statement_at"])
                add_link(target, "partly_settles", qid, mapping, "read: " + units[label]["statement_at"])
            else:
                omitted_dependencies.append((label, dep, "contextual or definitional reference; no proof-dependence assertion made"))

    def context_question(rel):
        label = rel["unit"]
        label = eid_to_label.get(label, label)
        src = " ".join(rel.get("result_ids", [])) + " " + rel.get("relation_detail", "")
        # These are deliberately questions common to both descriptions. They
        # assert neither a reduction nor an implication between their answers.
        if "ToniniZhang-ex-6.16" in src: return Q_FAITH
        if "ToniniZhang-ex-6.14" in src: return Q_FREE
        if "Liu2025-lem-12" in src or "Liu2025-cor-12.3" in src: return Q_SITE
        if label == "remark-cohomological-and-pro-comparisons":
            return Q_PRO if any(w in src for w in ["Fiorot", "Shiho", "pro-coherent", "Yang", "Jeffries"]) else Q_COHOM
        if label == "remark-derived-de-rham-literature": return Q_BROAD
        if label in {"section-introduction", "section-scope", "section-comparison", "remark-derived-comparison"}: return Q_BROAD
        return (unit_q(label) or [Q_BROAD])[0]

    lit_locs = defaultdict(list)
    for n, r in enumerate(literature, 2):
        for rid in re.split(r"\s*;\s*", r.get("relation_id", "")):
            if rid: lit_locs[rid].append(n)
    relations = outside["relations"]
    metadata_relations = []
    for rel in relations:
        rid, typ = rel["relation_id"], rel.get("relation_type", "").strip()
        lab = eid_to_label.get(rel["unit"], rel["unit"])
        unit_eid = units[lab]["index_eid"]
        result_ids = rel.get("result_ids", [])
        if not typ:
            if result_ids:
                raise ValueError("blank mathematical relation has result ids: " + rid)
            metadata_relations.append({"unit": lab, "relation_id": rid, "row_kind": rel.get("row_kind", "unit-coverage-only")})
            continue
        if not result_ids:
            raise ValueError("genuine relation has no outside atom: " + rid)
        if rid not in lit_locs:
            raise ValueError("relation not found in LITERATURE: " + rid)
        loc = "read: " + joined(f"LITERATURE.tsv:{n}-{n} (relation {rid})" for n in lit_locs[rid])
        mapping = " ".join(str(rel.get(k, "")).strip() for k in ["relation_detail", "hypothesis_comparison", "conclusion_comparison", "treatment", "notes"] if rel.get(k))
        for result in result_ids:
            if result not in entries and result not in external_existing:
                raise ValueError("missing outside atom: " + result)
            if result.endswith(":GrothendieckNotes-sec-1.8"):
                add_link(units["theorem-coherent-comparison"]["index_eid"], "settles", Q_COH,
                         "This literature row records the qualified question in the named archival atom, not a published proof. The chapter theorem supplies the answer with the locally Noetherian base and coherent coefficients retained. No partly_settles edge is attributed to the historical question itself. " + mapping,
                         loc, relation_id=rid)
            elif result.endswith(":BhattDeJong2011-rem-3.9"):
                add_link(witness, "refutes", result,
                         "The documented Q_p witness refutes only the unrestricted algebraic quasi-coherent coefficient reading of Remark 3.9 in arXiv:1110.5001v1. The complete formal and topologically quasi-nilpotent coefficient version is excluded from this refutation. " + mapping,
                         loc, relation_id=rid)
            elif result.endswith(":Ogus1975-site-paragraph-before-thm-4.6") or result.endswith(":NarvaezMacarro2009-cor-2.16-proof-graded-index"):
                qid = Q_SITE if "Ogus1975" in result else Q_DIFF
                add_link(unit_eid, "partly_settles", qid,
                         "Source-correction context only. The erroneous printed-text atom " + result + " is retained as an entry with its textual check; it is not represented as answering the shared question, and the valid source theorem is not refuted. " + mapping,
                         loc, relation_id=rid)
            elif typ == "the same result":
                add_link(unit_eid, "same", result, mapping, loc, relation_id=rid)
            elif typ == "a special case of the unit":
                add_link(result, "special_case_of", unit_eid, mapping, loc, relation_id=rid)
            elif typ == "a generalization of the unit":
                add_link(unit_eid, "special_case_of", result, mapping, loc, relation_id=rid)
            elif typ in {"a step of the unit’s proof", "a step of the unit's proof"}:
                add_link(unit_eid, "rests_on", result, mapping, loc, relation_id=rid)
            elif typ == "the same question in another setting":
                qid = context_question(rel)
                caution = "Contextual shared-question relation only: these two edges do not assert implication, reduction, or proof dependence between the results. "
                add_link(unit_eid, "partly_settles", qid, caution + mapping, loc, relation_id=rid)
                add_link(result, "partly_settles", qid, caution + mapping, loc, relation_id=rid)
            else:
                raise ValueError("unknown literature relation type: " + typ)
            if result in entries:
                qids = set(entries[result]["questions"].split(" ; ")) - {""}
                qids.update(unit_q(lab))
                if typ == "the same question in another setting": qids.add(context_question(rel))
                entries[result]["questions"] = joined(sorted(qids))
                entries[result]["objects"] = q_objects(sorted(qids))

    for lab, qid, kind, explanation in [
        ("theorem-coherent-comparison", Q_COH, "settles", "The base is locally Noetherian, the morphism flat and locally of finite presentation, and coefficients coherent; this is the qualified question formulated here."),
        ("theorem-flat-comparison", Q_ORD, "partly_settles", "Establishes the comparison for flat-valued coefficients of arbitrary rank under the stated hypotheses."),
        ("remark-formally-smooth-comparison", Q_ORD, "partly_settles", "Gives the classical smooth sufficient condition with arbitrary quasi-coherent coefficients and local formal lifting."),
        ("theorem-frobenius-divided", Q_ORD, "partly_settles", "Gives pure relative Frobenius as a sufficient condition in characteristic p, with arbitrary quasi-coherent coefficients."),
        ("proposition-cuspidal-comparison", Q_ORD, "partly_settles", "Gives singular sufficient cases including cusps without imposing Frobenius purity."),
        ("example-noetherian-nonfaithfulness", Q_ORD, "partly_settles", "Rules out the universal arbitrary-coefficient comparison, even for the specified finite free complete-intersection family."),
        ("example-nonnoetherian-nonfaithfulness", Q_WEAK, "partly_settles", "Rules out removing the base restriction uniformly, even for rank-one locally free coefficients."),
        ("example-cartier-without-stratification", Q_CONN, "partly_settles", "Separates one zero-p-curvature connection from the entire infinite sequence required for an ordinary stratification."),
    ]:
        add_link(units[lab]["index_eid"], kind, qid, explanation, units[lab]["proof_at"] or units[lab]["statement_at"])
    bad_assertion = f"E:{run}:BhattDeJong2011-rem-3.9"
    add_link(witness, "refutes", bad_assertion,
             "Only the unrestricted algebraic quasi-coherent/flat-connection equivalence in arXiv:1110.5001v1 Remark 3.9 is refuted. X=Spec(Z_p) and the nonzero algebraic module Q_p have zero ordinary pullback to every stated crystalline test. The complete formal and topologically quasi-nilpotent coefficient formulation in Lemma 2.8, Remark 2.9 and Notation 3.5 is not refuted.", witness_addr)

    # Preserve each event's identity, author, original date and actual scope.
    # Historical event row numbers refer to this return's unchanged historical
    # rows; we do not reinterpret old relative paths as current proof readings.
    for n, event in enumerate(events, 2):
        typ = TYPE_MAP.get(event["type"], event["type"])
        if typ not in CHECK_KINDS: raise ValueError("unknown check type: " + typ)
        eid = event["statement_id"]
        if eid not in entries and eid not in external_existing:
            raise ValueError("unresolved check subject: " + eid)
        rows["CHECKS"].append(dict(eid=eid, date=event["date"], who=event["who"], type=typ,
                                    scope=event["scope"], found=event["outcome"],
                                    record_at=f"CHECK_EVENTS.tsv:{n}-{n}", recorded_by=who))

    # A grouped source-application receipt can also index the exact outside
    # atoms named by those original source rows. Its scope is retained, so it
    # cannot be mistaken for an independent or whole-source proof reading.
    source_atom_map = defaultdict(set)
    for n, row in enumerate(literature, 2):
        source_atom_map[f"LITERATURE.tsv:{n}"].update(x for x in row.get("result_ids", "").split(" ; ") if x)
    for atom in outside_atoms.values():
        for rid in atom.get("source_row_ids", []):
            m = re.fullmatch(r"(root|core|frobenius|singular):(\d+)", rid)
            if m:
                source_atom_map[f"{SOURCE_TABLES[m[1]]}:{int(m[2]) + 1}"].add(atom["id"])
    atom_check_count = 0
    for n, event in enumerate(events, 2):
        if not event["event_id"].startswith("SEL-LIT-"): continue
        atoms = set()
        for loc in event["record_at"].split(" ; "):
            atoms.update(source_atom_map.get(loc.strip(), set()))
        for eid in sorted(atoms):
            if eid == event["statement_id"]: continue
            rows["CHECKS"].append(dict(eid=eid, date=event["date"], who=event["who"],
                                        type=TYPE_MAP.get(event["type"], event["type"]),
                                        scope="Atomic source indexed from the exact source-row locator(s) in this grouped application receipt. " + event["scope"],
                                        found=event["outcome"], record_at=f"CHECK_EVENTS.tsv:{n}-{n}", recorded_by=who))
            atom_check_count += 1

    for action, target, why in [
        ("investigate", Q_ORD, "Characterize further flat finitely presented morphisms with the arbitrary quasi-coherent comparison; the sufficient cases and counterexamples in this return do not give a characterization."),
        ("investigate", Q_WEAK, "Find useful weaker base hypotheses for coherent comparison; no theorem for all coherent or all weakly proregular base rings is established by these arguments."),
    ]:
        rows["TODO"].append(dict(action=action, target=target, owner="research programme", why=why, recorded_by=who, date=date))

    rows["ENTRIES"] = list(entries.values())
    rows["QUESTIONS"] = list(questions.values())
    rows["OBJECTS"] = list(objects.values())

    # All graph endpoints must be emitted here or explicitly present in the
    # supplied existing index. The original paper rows are not overwritten.
    known_ids = set(entries) | set(questions) | set(objects) | set(external_existing)
    for link in rows["LINKS"]:
        assert link["kind"] in LINK_KINDS, link
        assert link["a"] in known_ids and link["b"] in known_ids, link
        if link["via"]: assert all(v in known_ids for v in link["via"].split(" ; ")), link
        assert link["written_at"], link
        if link["kind"] == "same": assert link["map"] and link["a"] != link["b"], link
    for e in rows["ENTRIES"]:
        assert e["kind"] in ENTRY_KINDS
        for field in ["questions", "objects"]:
            assert all(x in known_ids for x in e[field].split(" ; ") if x), e
        for field in ["statement_at", "proof_at"]:
            value = e[field]
            if not value or value.startswith("cite: "): continue
            match = re.fullmatch(r"(.+):(\d+)-(\d+)", value)
            assert match, (e["eid"], field, value)
            path, lo, hi = root / match[1], int(match[2]), int(match[3])
            assert path.is_file() and 1 <= lo <= hi <= len(path.read_text(encoding="utf-8").splitlines()), (e["eid"], field, value)
    chapter_lines = (root / "chapter/stratifications.tex").read_text(encoding="utf-8").splitlines()
    for label, unit in units.items():
        loc = re.fullmatch(r"chapter/stratifications.tex:(\d+)-(\d+)", unit["statement_at"])
        assert loc, unit
        assert any("\\label{" + label + "}" in line for line in chapter_lines[int(loc[1]) - 1:int(loc[2])]), unit
    for q in questions.values():
        assert not q["parent"] or q["parent"] in questions, q
        assert all(o in objects for o in q["objects"].split(" ; ") if o), q
    assert len(units) == 46 and len(set(units) & old_labels) == 38
    assert all(u["index_eid"] in entries for u in units.values())
    assert all(x in entries for x in outside_atoms)
    assert not (set(entries) & {x["paper_eid"] for x in seed["paper_alignment"]})
    real_relations = {r["relation_id"] for r in relations if r.get("relation_type", "").strip()}
    assert set(relation_links) == real_relations, (set(relation_links) ^ real_relations)
    for c in rows["CHECKS"]:
        assert c["type"] in CHECK_KINDS
        n = int(c["record_at"].split(":")[1].split("-")[0])
        assert 2 <= n <= len(events) + 1
    if bad_assertion not in entries: raise ValueError("Bhatt-de Jong exact erratum atom absent")
    graph_subjects = {x for l in rows["LINKS"] for x in [l["a"], l["b"]]} | {c["eid"] for c in rows["CHECKS"]}
    refs_to_existing = sorted(graph_subjects - set(entries) - set(questions) - set(objects))

    output = root / "INDEX_STAGING"
    output.mkdir(exist_ok=True)
    for name, headers in HEADERS.items():
        with (output / (name + ".tsv")).open("w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=headers, delimiter="\t", lineterminator="\n")
            w.writeheader()
            w.writerows(rows[name])
    counts = {k: len(v) for k, v in rows.items()}
    inputs = ["programs/assemble_index.py", "programs/index_seed.json", "UNITS.tsv", "RECORDS.jsonl", "CHECK_EVENTS.tsv", "LITERATURE.tsv",
              "reviews/outside_results.json", "chapter/stratifications.tex", "reviews/index_statement_alignment.md",
              "reviews/literature_errata_review_this_run.md", "reviews/bhatt_de_jong_scope_check.md"]
    summary = {
        "run_id": run, "date": date, "scope": "index assembly and consistency; not an additional mathematical proof check",
        "counts": counts, "chapter_units": 46, "retained_chapter_ids": 38, "new_chapter_ids": 8,
        "documented_nonchapter_counterexamples": 1, "outside_atoms": len(outside_atoms),
        "stacks_atoms_emitted": len(tags), "genuine_literature_relations": len(real_relations),
        "coverage_only_relations": metadata_relations, "relation_link_rows": dict(relation_links),
        "check_events": len(events), "outside_atom_check_projections": atom_check_count,
        "historical_check_rows_preserved_byte_for_byte": historical["rows"],
        "existing_index_ids_referenced_without_rewrite": refs_to_existing,
        "contextual_or_definitional_references_not_promoted_to_proof_edges": omitted_dependencies,
        "input_sha256": {f: sha(root / f) for f in inputs},
        "output_sha256": {name + ".tsv": sha(output / (name + ".tsv")) for name in HEADERS},
    }
    (root / "reviews/index_audit.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    md = ["# Final index assembly audit", "", f"Date: {date} (Europe/Berlin).", f"Assembler: {who}.", "",
          "This is a deterministic assembly and consistency audit. It adds no mathematical proof check beyond the separately recorded statement comparisons and CHECK_EVENTS receipts.", "",
          "## Coverage and identities", "", f"The six exact-schema tables contain: {', '.join(f'{k} {v}' for k,v in counts.items())}.",
          "All 46 chapter units have entries: 38 retain E:STACKS_EXT_01 identifiers and eight use E:STACKS_EXT_01_LIBRARY. New chapter identifiers record added exposition and examples, not a claim of mathematical priority. The lifted-Frobenius theorem's provenance explicitly credits Berthelot's theorem and the classical smooth crystal comparison. The documented Bhatt–de Jong counterexample has one additional nonchapter entry; RECORDS remains a 46-unit chapter record.",
          f"The literature inventory contains {len(outside_atoms)} mapped atomic source entries, including {sum(e.startswith('E:stacks:') for e in outside_atoms)} Stacks identities. The index emits {len(tags)} Stacks source entries in total, including dependencies recorded in the chapter and Stacks statements actually checked in this run. These sets overlap; they are not additive counts of distinct sources.",
          "The twelve original-paper statement identities are linked after direct statement comparison. They remain external existing-index references: their original records, authorship and provenance are not overwritten. The identification maps disclose explanatory additions and restrict equality to the compared primary assertion.", "",
          "## Literature relations", "", f"All {len(real_relations)} genuine literature relation IDs occur in LINKS written_at addresses. Coverage-only rows are excluded from mathematical links; their units remain represented by ENTRIES.",
          "For ordinary ‘the same question in another setting’ rows, the two partly_settles edges encode only the stated shared question. They assert no implication, reduction, equivalence, or proof dependence between the results. The historical §1.8 question is instead traced to the chapter theorem's settles edge; an unanswered archival question is not asserted to be a partial answer. The Bhatt–de Jong erratum row is traced to the specific refutes edge. The Ogus and Narvaez textual-erratum rows have only the chapter-to-question edge and an explicit correction map, never an edge claiming that the erroneous printed assertion answers the question. Proof-dependence edges are limited to actual proof-bearing unit uses and literature relations explicitly classified as proof steps.",
          "Outside result entries contain exact citation addresses; they do not copy statement text. The Q_p witness refutes only the unrestricted algebraic reading of arXiv:1110.5001v1 Remark 3.9. The complete formal coefficient description, Ogus's cohomological theorem, and Narvaez Macarro's valid Corollary 2.16 are not targets of a refutation link.", "",
          "## Checks and locators", "", f"All {len(events)} CHECK_EVENTS rows are represented, preserving the recorded checker, original date, outcome and actual scope. The allowed index check-type spelling is normalized mechanically. {atom_check_count} additional index rows point to those same grouped source-application receipts for the exact atoms identified by original source-row locators; they do not represent new checks.",
          "Every CHECKS record_at points to an actual row range in the final CHECK_EVENTS.tsv. The 180 inherited CHECK_EVENTS rows were compared byte-for-byte with the supplied prior return, and the assembler verifies the recorded prefix SHA256. Every local ENTRIES statement_at and proof_at is a present file and valid line range; every chapter statement range contains the actual matching label. Where a proof is written inside a labelled remark or example rather than a separate proof environment, proof_at points to that complete labelled unit, preserving the earlier index's evidence convention. All graph endpoints resolve to emitted IDs or an explicitly captured existing index ID. Questions and objects reuse the supplied area/object identities before adding narrower objects and questions.",
          "Historical check scopes are retained as historical evidence; a prior run's relative locator is not reinterpreted as a fresh reading of the current chapter. Citation-address fields do not distribute primary-source extracts.", "",
          "## Reproduction", "", "Run `python programs/assemble_index.py` from any directory after the final record and literature files are present. The default root is the script's parent deliverable directory. The script requires only the Python standard library and the returned metadata and records. It does not require source PDFs, network access, or the scratch workspace.",
          "The JSON companion records input/output SHA256 values, the existing-index IDs used without rewrite, all relation-ID-to-LINKS-row mappings, and contextual references deliberately not converted into proof dependencies. Run `python programs/check_index_reproduction.py` to repeat the isolated-copy comparison; its result is recorded in reviews/index_reproduction_receipt.json.", "",
          "The two TODO entries concern the mathematical research questions left by the chapter. They are not unfinished assembly or source-verification tasks.", ""]
    (root / "reviews/index_audit.md").write_text("\n".join(md), encoding="utf-8")
    print(json.dumps({"counts": counts, "genuine_relations": len(real_relations), "check_events": len(events), "chapter_sha256": summary["input_sha256"]["chapter/stratifications.tex"]}, indent=2))


if __name__ == "__main__":
    main()
