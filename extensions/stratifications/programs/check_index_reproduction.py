#!/usr/bin/env python3
"""Verify the index in an isolated metadata-only directory and save a receipt."""
import argparse
import collections
import csv
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    p = parser.parse_args().root.resolve()
    audit = json.loads((p / "reviews/index_audit.json").read_text(encoding="utf-8"))
    seed = json.loads((p / "programs/index_seed.json").read_text(encoding="utf-8"))
    with tempfile.TemporaryDirectory(prefix="stacks-index-repro-") as temporary:
        q = Path(temporary)
        for relative in audit["input_sha256"]:
            destination = q / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(p / relative, destination)
        subprocess.run([sys.executable, str(q / "programs/assemble_index.py")], cwd=q,
                       check=True, capture_output=True, text=True)
        files = ["INDEX_STAGING/" + name + ".tsv" for name in audit["counts"]]
        files += ["reviews/index_audit.json", "reviews/index_audit.md"]
        equal = {f: (p / f).read_bytes() == (q / f).read_bytes() for f in files}
        assert all(equal.values()), equal

    tables = {}
    for name, count in audit["counts"].items():
        path = p / "INDEX_STAGING" / (name + ".tsv")
        with path.open(encoding="utf-8", newline="") as stream:
            tables[name] = list(csv.DictReader(stream, delimiter="\t"))
        assert len(tables[name]) == count
        assert len(path.read_text(encoding="utf-8").splitlines()) == count + 1, (name, "multiline cell")
    links, checks = tables["LINKS"], tables["CHECKS"]
    outside = json.loads((p / "reviews/outside_results.json").read_text(encoding="utf-8"))
    covered = {row["eid"] for row in checks}
    uncovered = [r["id"] for r in outside["results"] if r["id"] not in covered]
    assert not uncovered, ("source atoms without recorded check", uncovered)
    alternatives = ("BhattCompletions2012-lem-3.11", "BhattCompletions2012-cor-3.12")
    assert all(r["kind"] != "rests_on" for r in links if r["b"].endswith(alternatives))
    assert all(r["b"].endswith(":BhattDeJong2011-rem-3.9") for r in links if r["kind"] == "refutes")
    assert sum(r["kind"] == "same" for r in links) == 12
    receipt = {
        "date": seed["date"],
        "who": seed["recorded_by"] + ", /root/independent_frobenius",
        "scope": "Deterministic index assembly, portability, row/address and semantic-edge consistency; no additional mathematical proof check",
        "command": "python programs/check_index_reproduction.py",
        "isolated_inputs": "Only files named in index_audit.json input_sha256 were copied to a temporary directory; no source PDF, original input tree or scratch source extract was present.",
        "byte_identical_outputs": equal,
        "counts": audit["counts"],
        "actual_check_events": audit["check_events"],
        "additional_source_atom_index_rows": audit["outside_atom_check_projections"],
        "mapped_atomic_source_entries": len(outside["results"]),
        "including_stacks_identities": sum(r["id"].startswith("E:stacks:") for r in outside["results"]),
        "source_atoms_without_index_check": uncovered,
        "genuine_literature_relations": audit["genuine_literature_relations"],
        "historical_check_prefix_rows": audit["historical_check_rows_preserved_byte_for_byte"],
        "link_kinds": dict(collections.Counter(r["kind"] for r in links)),
        "chapter_sha256": audit["input_sha256"]["chapter/stratifications.tex"],
        "literature_sha256": audit["input_sha256"]["LITERATURE.tsv"],
        "check_events_sha256": audit["input_sha256"]["CHECK_EVENTS.tsv"],
        "index_audit_sha256": hashlib.sha256((p / "reviews/index_audit.json").read_bytes()).hexdigest(),
        "reproduction_program_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    (p / "reviews/index_reproduction_receipt.json").write_text(
        json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(receipt, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
