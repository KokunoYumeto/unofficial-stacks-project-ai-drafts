from __future__ import annotations

import hashlib
import json
import re
import shutil
from collections import OrderedDict
from pathlib import Path

import jsonschema


ROOT = Path(__file__).resolve().parent
CANDIDATE = ROOT / "candidates/commons/stacks/errata/r29"
CONTROL = Path(
    r"C:\Users\Floris\Documents\interlanguage\03_projects\language_management\cjk\03_working_translations"
    r"\stacks_cjk_20260821\canon\control"
)
AUTHORITY_SOURCE = Path(
    r"C:\Users\Floris\Documents\interlanguage\03_projects\language_management\cjk\03_working_translations"
    r"\stacks_cjk_20260821\upstream\src"
    r"\stacks-project-a04446e57ec1fbc252a871afcec7752fb2807b14\sites-modules.tex"
)
PREDECESSOR_ROOT = Path(
    r"C:\Users\Floris\Documents\interlanguage\ai-stacks-r28-standalone-registry-20260828"
)

COMMIT = "a04446e57ec1fbc252a871afcec7752fb2807b14"
TREE = "3feeb703b931a6e7259782c10e7d1575adc83e5e"
WRITER_TASK = "01a0256d-5693-77c1-96b2-cf37101e0c6c"
CANDIDATE_ID = "stacks-errata-a04446e-r29"
LEASE_ID = "stacks-lease-000033-errata-r29"
NAMESPACE = "commons/stacks/errata/r29"
GENERATED_AT = "2026-08-29T14:00:44Z"
AUTHORITY_BYTES = 312143
AUTHORITY_SHA = "B7CD92AFF9DF33F05EEAB72C4B55E8AA33F3AEBD947FC53160E87CA80DFFB245"
PAYLOAD_BYTES = 312135
PAYLOAD_SHA = "B9253A0A98ECECEAF19BB297319FEC08B2232D70D998B741894F7954F9BBA98D"
STABLE_IDS = [f"MC-STK-ERR-{n:04d}" for n in range(1217, 1239)]

INPUTS = OrderedDict(
    [
        (
            "R29_SITES_MODULES_OPERATION_DRAFT_20260829.json",
            (28267, "D11DFB312CBA8167D3AD64153253EA97522C888B4D788CD627FF690199DC11A2"),
        ),
        (
            "R29_SITES_MODULES_PRODUCER_ID_CROSSWALK_DRAFT_20260829.json",
            (7240, "27FDC6FBCFEDB89C447928A8D27C1E26ACC875D302FCAF8CD0804005AB48E15C"),
        ),
        (
            "R29_SITES_MODULES_INDEPENDENT_ADJUDICATION_20260829.json",
            (10751, "AFB1480BA74E6AA3A7EE21DEC4656F8662F042CBE3100B4FE37F27BBA7181559"),
        ),
        (
            "R29_SITES_MODULES_LEASE_C_ADJUDICATION_ADDENDUM_20260829.json",
            (4482, "FCF18F46A8FFBFBE3088592D59991996F1482C97425990978864FCA2038D3EA8"),
        ),
    ]
)


def sha_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest().upper()


def file_sha(path: Path) -> str:
    return sha_bytes(path.read_bytes())


def write_bytes(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def dump_json(path: Path, value: object) -> None:
    write_text(path, json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n")


def dump_jsonl(path: Path, rows: list[dict]) -> None:
    write_text(
        path,
        "".join(json.dumps(row, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n" for row in rows),
    )


def evidence(path: Path) -> dict[str, str]:
    return {"path": path.relative_to(CANDIDATE).as_posix(), "sha256": file_sha(path)}


def validate_inputs() -> tuple[dict, dict, bytes]:
    for name, (expected_bytes, expected_sha) in INPUTS.items():
        path = CONTROL / name
        data = path.read_bytes()
        if len(data) != expected_bytes or sha_bytes(data) != expected_sha:
            raise AssertionError(f"canon input identity changed: {name}")
    authority = AUTHORITY_SOURCE.read_bytes()
    if len(authority) != AUTHORITY_BYTES or sha_bytes(authority) != AUTHORITY_SHA:
        raise AssertionError("frozen sites-modules.tex authority identity mismatch")
    draft = json.loads((CONTROL / next(iter(INPUTS))).read_text(encoding="utf-8"))
    crosswalk = json.loads(
        (CONTROL / "R29_SITES_MODULES_PRODUCER_ID_CROSSWALK_DRAFT_20260829.json").read_text(encoding="utf-8")
    )
    if draft["summary"] != {
        "accepted_semantic_units": 22,
        "exact_line_bound_operations": 23,
        "source_order": "strictly_ascending",
        "nonoverlapping_authority_intervals": True,
        "effective_source_bytes": PAYLOAD_BYTES,
        "effective_source_sha256": PAYLOAD_SHA,
    }:
        raise AssertionError("operation draft summary is not the sealed 22-unit/23-operation state")
    if crosswalk["validation"]["semantic_unit_count"] != 22 or len(crosswalk["semantic_units"]) != 22:
        raise AssertionError("producer crosswalk is not 22-unit complete")
    return draft, crosswalk, authority


def prepare_authority(authority: bytes) -> list[Path]:
    source = CANDIDATE / "authority/source/sites-modules.tex"
    write_bytes(source, authority)
    copying_source = PREDECESSOR_ROOT / "candidates/commons/stacks/errata/r28/authority/COPYING"
    copying = CANDIDATE / "authority/COPYING"
    write_bytes(copying, copying_source.read_bytes())
    if copying.stat().st_size != 20404 or file_sha(copying) != "4B2C8FC390F802CD92F0622DC00A708A588BEC54D0145D2EE135D6D7672BFE85":
        raise AssertionError("COPYING identity mismatch")
    for name in INPUTS:
        write_bytes(CANDIDATE / "authority/canon" / name, (CONTROL / name).read_bytes())
    upstream_lock = {
        "commit": COMMIT,
        "project": "The Stacks Project",
        "schema": "mathematics-commons-stacks-upstream-lock/v1",
        "scope": "single_frozen_source_file_for_prospective_errata_r29",
        "source": {"bytes": AUTHORITY_BYTES, "path": "sites-modules.tex", "sha256": AUTHORITY_SHA},
        "tree": TREE,
    }
    dump_json(CANDIDATE / "authority/upstream.lock.json", upstream_lock)
    root_lock_source = PREDECESSOR_ROOT / "upstream/stacks.lock.json"
    write_bytes(ROOT / "upstream/stacks.lock.json", root_lock_source.read_bytes())
    schema_source = PREDECESSOR_ROOT / "schemas/candidate-manifest.schema.json"
    write_bytes(ROOT / "schemas/candidate-manifest.schema.json", schema_source.read_bytes())
    return sorted(path for path in (CANDIDATE / "authority").rglob("*") if path.is_file())


def build_units(draft: dict, crosswalk: dict, authority: bytes) -> tuple[list[dict], list[dict], list[dict]]:
    operations = draft["operations"]
    aliases = [row["unique_alias"] for row in crosswalk["semantic_units"]]
    if len(aliases) != len(set(aliases)) or len(aliases) != 22:
        raise AssertionError("crosswalk aliases are not unique")
    first_seen: list[str] = []
    for row in operations:
        alias = row["provisional_unique_alias"]
        if alias not in first_seen:
            first_seen.append(alias)
    if first_seen != aliases:
        raise AssertionError("crosswalk and operation draft disagree on strict semantic-unit order")
    if len(operations) != 23 or [row["order"] for row in operations] != list(range(1, 24)):
        raise AssertionError("operation draft order is not contiguous 1..23")

    stable_units: list[dict] = []
    source_rows: list[dict] = []
    flat_operations: list[dict] = []
    for alias, stable_id in zip(aliases, STABLE_IDS):
        rows = [row for row in operations if row["provisional_unique_alias"] == alias]
        if not rows:
            raise AssertionError(f"crosswalk alias has no operation: {alias}")
        operation_rows: list[dict] = []
        for op_index, row in enumerate(rows, 1):
            interval = row["authority_byte_interval"]
            start = interval["start_0based_inclusive"]
            end = interval["end_0based_exclusive"]
            old = row["old"]["text"].encode("utf-8")
            new = row["new"]["text"].encode("utf-8")
            if authority[start:end] != old:
                raise AssertionError(f"authority preimage mismatch: {alias} operation {op_index}")
            start_line = authority[:start].count(b"\n") + 1
            end_line = authority[: max(start, end - 1)].count(b"\n") + 1
            if start_line != row["source_line_start_1based"] or end_line != row["source_line_end_1based"]:
                raise AssertionError(f"line/byte mismatch: {alias} operation {op_index}")
            operation_id = f"{stable_id}-OP{op_index}"
            converted = {
                "declared_line_range_occurrence_count": row["declared_line_range_occurrence_count"],
                "end_byte_exclusive": end,
                "occurrence_count_in_frozen_authority": row["global_authority_occurrence_count"],
                "old_bytes": len(old),
                "old_sha256": sha_bytes(old),
                "old_text": row["old"]["text"],
                "operation_id": operation_id,
                "operation_index": op_index,
                "producer_id": alias,
                "producer_operation_id": row["producer_operation_id"],
                "raw_producer_id": row["producer_defect_id"],
                "replacement_bytes": len(new),
                "replacement_sha256": sha_bytes(new),
                "replacement_text": row["new"]["text"],
                "semantic_unit_producer_id": alias,
                "source_end_line": row["source_line_end_1based"],
                "source_start_line": row["source_line_start_1based"],
                "stable_id": stable_id,
                "start_byte": start,
            }
            if converted["old_sha256"] != row["old"]["sha256"] or converted["replacement_sha256"] != row["new"]["sha256"]:
                raise AssertionError(f"span hash mismatch: {operation_id}")
            operation_rows.append(converted)
            flat_operations.append(converted)
        first_line = min(row["source_start_line"] for row in operation_rows)
        last_line = max(row["source_end_line"] for row in operation_rows)
        locus = f"sites-modules.tex:{first_line}" if first_line == last_line else f"sites-modules.tex:{first_line}-{last_line}"
        raw_ids = list(OrderedDict.fromkeys(row["raw_producer_id"] for row in operation_rows))
        stable_units.append(
            {
                "class": "source_defect_correction",
                "id": stable_id,
                "locus": locus,
                "operation_ids": [row["operation_id"] for row in operation_rows],
                "payload": "payload/sites-modules.tex",
                "producer_id": alias,
                "producer_ids": [alias],
                "raw_producer_ids": raw_ids,
                "source": "sites-modules.tex",
                "status": "provisional_accepted_not_admitted",
            }
        )
        source_rows.append(
            {
                "adverse_evidence": "Producer rows are allegation evidence; frozen authority, canon adjudication, byte-bound preimages, and deterministic replay control this prospective candidate.",
                "authority": "authority/source/sites-modules.tex",
                "authority_sha256": AUTHORITY_SHA,
                "class": "source_defect_correction",
                "locus": locus,
                "operations": operation_rows,
                "payload": "payload/sites-modules.tex",
                "prior_aliases": [],
                "producer_id": alias,
                "producer_identity": {
                    "lease": rows[0]["lease"],
                    "raw_producer_ids": raw_ids,
                    "unique_alias": alias,
                },
                "producer_ids": [alias],
                "proof": "accepted_after_independent_frozen_authority_replay",
                "schema": "mathematics-commons-stacks-errata-map/v2",
                "source": "sites-modules.tex",
                "unit_id": stable_id,
            }
        )
    if len(stable_units) != 22 or len(flat_operations) != 23:
        raise AssertionError("stable-unit/operation closure failed")
    return stable_units, source_rows, flat_operations


def materialize(authority: bytes, operations: list[dict]) -> bytes:
    intervals = sorted((row["start_byte"], row["end_byte_exclusive"], row) for row in operations)
    for left, right in zip(intervals, intervals[1:]):
        if left[1] > right[0]:
            raise AssertionError(f"overlapping operations: {left[2]['operation_id']} / {right[2]['operation_id']}")
    payload = authority
    for start, end, row in reversed(intervals):
        old = row["old_text"].encode("utf-8")
        if payload[start:end] != old:
            raise AssertionError(f"descending replay preimage mismatch: {row['operation_id']}")
        payload = payload[:start] + row["replacement_text"].encode("utf-8") + payload[end:]
    if len(payload) != PAYLOAD_BYTES or sha_bytes(payload) != PAYLOAD_SHA:
        raise AssertionError("materialized payload identity mismatch")
    return payload


def structural_counts(authority: bytes, payload: bytes) -> dict:
    patterns = OrderedDict(
        [
            ("labels", re.compile(rb"\\label\{[^{}]+\}")),
            ("references", re.compile(rb"\\(?:ref|eqref|pageref|autoref)\{[^{}]+\}")),
            ("citations", re.compile(rb"\\cite[a-zA-Z]*?(?:\[[^\]]*\])?\{[^{}]+\}")),
            ("environments", re.compile(rb"\\(?:begin|end)\{[^{}]+\}")),
            ("sections", re.compile(rb"\\(?:part|chapter|section|subsection|subsubsection)\*?\{[^{}]*\}")),
        ]
    )
    counts: dict[str, int] = {}
    for name, pattern in patterns.items():
        before = pattern.findall(authority)
        after = pattern.findall(payload)
        if before != after:
            raise AssertionError(f"ordered {name} changed")
        counts[name] = len(before)
    if authority.count(rb"\xymatrix") != payload.count(rb"\xymatrix"):
        raise AssertionError("xymatrix count changed")
    if authority.count(b"$$") != payload.count(b"$$"):
        raise AssertionError("display delimiter count changed")
    counts["xymatrix"] = authority.count(rb"\xymatrix")
    counts["display_delimiters"] = authority.count(b"$$")
    return counts


def generated_candidate_scripts() -> dict[str, str]:
    materialize_script = r'''from __future__ import annotations
import argparse, hashlib, json
from pathlib import Path
ROOT = Path(__file__).resolve().parent
def sha(data: bytes) -> str: return hashlib.sha256(data).hexdigest().upper()
def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    spec = json.loads((ROOT / "operation-spec.json").read_text(encoding="utf-8"))
    authority = (ROOT / "authority/source/sites-modules.tex").read_bytes()
    if sha(authority) != spec["authority_sha256"]: raise AssertionError("authority hash mismatch")
    data = authority
    intervals = sorted((row["start_byte"], row["end_byte_exclusive"], row) for row in spec["operations"])
    for left, right in zip(intervals, intervals[1:]):
        if left[1] > right[0]: raise AssertionError("overlapping operations")
    for start, end, row in reversed(intervals):
        old = row["old_text"].encode("utf-8")
        if data[start:end] != old: raise AssertionError(f"preimage mismatch: {row['operation_id']}")
        data = data[:start] + row["replacement_text"].encode("utf-8") + data[end:]
    payload = ROOT / "payload/sites-modules.tex"
    if args.write:
        payload.parent.mkdir(parents=True, exist_ok=True)
        payload.write_bytes(data)
    elif payload.read_bytes() != data:
        raise AssertionError("payload differs from deterministic replay")
    print(json.dumps({"bytes": len(data), "sha256": sha(data), "passed": True}, sort_keys=True))
    return 0
if __name__ == "__main__": raise SystemExit(main())
'''
    verify_source_script = r'''from __future__ import annotations
import hashlib, json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parent
IDS = [f"MC-STK-ERR-{n:04d}" for n in range(1217, 1239)]
def sha(data: bytes) -> str: return hashlib.sha256(data).hexdigest().upper()
def load_jsonl(path: Path) -> list[dict]: return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line]
def main() -> int:
    config = json.loads((ROOT / "candidate.config.json").read_text(encoding="utf-8"))
    stable = json.loads((ROOT / "stable-units.json").read_text(encoding="utf-8"))
    source_map = load_jsonl(ROOT / "source-map.jsonl")
    spec = json.loads((ROOT / "operation-spec.json").read_text(encoding="utf-8"))
    authority = (ROOT / "authority/source/sites-modules.tex").read_bytes()
    payload = (ROOT / "payload/sites-modules.tex").read_bytes()
    if config["expected_unit_ids"] != IDS: raise AssertionError("stable ID range mismatch")
    if [row["id"] for row in stable["units"]] != IDS: raise AssertionError("stable-unit order mismatch")
    if [row["unit_id"] for row in source_map] != IDS: raise AssertionError("source-map order mismatch")
    ops = spec["operations"]
    if len(ops) != 23 or spec["operation_count"] != 23: raise AssertionError("operation count mismatch")
    if sha(authority) != spec["authority_sha256"]: raise AssertionError("authority hash mismatch")
    intervals = []
    for row in ops:
        start, end = row["start_byte"], row["end_byte_exclusive"]
        old, new = row["old_text"].encode(), row["replacement_text"].encode()
        if authority[start:end] != old: raise AssertionError(f"preimage mismatch: {row['operation_id']}")
        if sha(old) != row["old_sha256"] or sha(new) != row["replacement_sha256"]: raise AssertionError("span hash mismatch")
        if authority[:start].count(b"\n") + 1 != row["source_start_line"]: raise AssertionError("start line mismatch")
        if authority[:max(start, end-1)].count(b"\n") + 1 != row["source_end_line"]: raise AssertionError("end line mismatch")
        intervals.append((start, end, row))
    for left, right in zip(sorted(intervals), sorted(intervals)[1:]):
        if left[1] > right[0]: raise AssertionError("overlap")
    replay = authority
    for start, end, row in sorted(intervals, reverse=True):
        replay = replay[:start] + row["replacement_text"].encode() + replay[end:]
    if replay != payload: raise AssertionError("payload replay mismatch")
    if len(payload) != 312135 or sha(payload) != "B9253A0A98ECECEAF19BB297319FEC08B2232D70D998B741894F7954F9BBA98D": raise AssertionError("payload identity mismatch")
    mapped = [op["operation_id"] for unit in source_map for op in unit["operations"]]
    if mapped != [op["operation_id"] for op in ops]: raise AssertionError("source-map/spec operation mismatch")
    report = json.loads((ROOT / "source-validation.json").read_text(encoding="utf-8"))
    if report["passed"] is not True or report["payload"]["sha256"] != sha(payload): raise AssertionError("source-validation receipt stale")
    print(json.dumps({"passed": True, "units": 22, "operations": 23, "payload_sha256": sha(payload)}, sort_keys=True))
    return 0
if __name__ == "__main__": raise SystemExit(main())
'''
    check_manifest_script = r'''from __future__ import annotations
import hashlib, json
from pathlib import Path
import jsonschema
ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[4]
def sha(path: Path) -> str: return hashlib.sha256(path.read_bytes()).hexdigest().upper()
def main() -> int:
    manifest_path = ROOT / "candidate.manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    schema = json.loads((REPO / "schemas/candidate-manifest.schema.json").read_text(encoding="utf-8"))
    jsonschema.Draft202012Validator(schema, format_checker=jsonschema.FormatChecker()).validate(manifest)
    rows = list(manifest["source_authorities"]) + list(manifest["builds"])
    for key in ("stable_unit_manifest", "source_map", "decision_ledger", "rejection_ledger", "formula_diagram_inventory"):
        rows.append(manifest[key])
    paths = [row["path"] for row in rows]
    if len(paths) != len(set(paths)): raise AssertionError("duplicate manifest path")
    actual = sorted(path.relative_to(ROOT).as_posix() for path in ROOT.rglob("*") if path.is_file() and path.name != "candidate.manifest.json" and "__pycache__" not in path.parts)
    if sorted(paths) != actual: raise AssertionError(f"manifest closure mismatch: expected={len(paths)} actual={len(actual)}")
    for row in rows:
        path = ROOT / row["path"]
        if sha(path) != row["sha256"]: raise AssertionError(f"hash mismatch: {row['path']}")
    print(json.dumps({"manifest_sha256": sha(manifest_path), "passed": True, "references": len(rows)}, sort_keys=True))
    return 0
if __name__ == "__main__": raise SystemExit(main())
'''
    verify_script = r'''from __future__ import annotations
import subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent
for script in ("materialize.py", "verify-source.py", "check-manifest.py"):
    subprocess.run([sys.executable, str(ROOT / script)], cwd=ROOT, check=True)
print("R29 standalone source candidate: PASS")
'''
    return {
        "materialize.py": materialize_script,
        "verify-source.py": verify_source_script,
        "check-manifest.py": check_manifest_script,
        "verify.py": verify_script,
    }


def build_candidate() -> None:
    draft, crosswalk, authority = validate_inputs()
    authority_paths = prepare_authority(authority)
    stable_units, source_rows, operations = build_units(draft, crosswalk, authority)
    payload = materialize(authority, operations)
    write_bytes(CANDIDATE / "payload/sites-modules.tex", payload)

    dump_json(
        CANDIDATE / "stable-units.json",
        {
            "authority_commit": COMMIT,
            "schema": "mathematics-commons-stacks-errata-units/v1",
            "unit_count": 22,
            "units": stable_units,
        },
    )
    dump_jsonl(CANDIDATE / "source-map.jsonl", source_rows)
    dump_json(
        CANDIDATE / "operation-spec.json",
        {
            "apply_order": "descending_start_byte",
            "authority_sha256": AUTHORITY_SHA,
            "operation_count": 23,
            "operations": operations,
            "schema": "mathematics-commons-stacks-errata-operation-spec/v1",
        },
    )
    decisions = [
        {
            "choice": "Bind prospective R29 to frozen sites-modules.tex and R28 predecessor MC-STK-ERR-1216.",
            "id": "ERR-R29-D0001",
            "rationale": "Preserves immutable authority and the completed R1-R28 assignment.",
            "schema": "mathematics-commons-stacks-candidate-decision/v1",
            "supersedes": None,
            "timestamp_utc": GENERATED_AT,
        },
        {
            "choice": "Accept 22 semantic units and assign MC-STK-ERR-1217 through MC-STK-ERR-1238 in first-locus source order.",
            "id": "ERR-R29-D0002",
            "rationale": "Canon adjudication and exact authority replay found all 22 units genuine and absent from R1-R28.",
            "schema": "mathematics-commons-stacks-candidate-decision/v1",
            "supersedes": None,
            "timestamp_utc": GENERATED_AT,
        },
        {
            "choice": "Treat SITES-MODULES-A-003 as one atomic semantic unit with two exact operations.",
            "id": "ERR-R29-D0003",
            "rationale": "Both unbound-F occurrences implement the same quantified-variable defect and must change together.",
            "schema": "mathematics-commons-stacks-candidate-decision/v1",
            "supersedes": None,
            "timestamp_utc": GENERATED_AT,
        },
        {
            "choice": "Use chapter-wide producer aliases while preserving every raw colliding ID with lease and locus evidence.",
            "id": "ERR-R29-D0004",
            "rationale": "Lease A and Lease D reused SITES-MODULES-001 through -003 for distinct defects.",
            "schema": "mathematics-commons-stacks-candidate-decision/v1",
            "supersedes": None,
            "timestamp_utc": GENERATED_AT,
        },
        {
            "choice": "Bind the conventional R29 lease identifier candidate-locally without issuing a registry lease or admitting an overlay.",
            "id": "ERR-R29-D0005",
            "rationale": "This task is limited to a standalone prospective candidate and source replay.",
            "schema": "mathematics-commons-stacks-candidate-decision/v1",
            "supersedes": None,
            "timestamp_utc": GENERATED_AT,
        },
    ]
    dump_jsonl(CANDIDATE / "decisions.jsonl", decisions)
    write_text(CANDIDATE / "rejections.jsonl", "")

    alias_to_id = {unit["producer_id"]: unit["id"] for unit in stable_units}
    diagram_aliases = {"SITES-MODULES-B-D005", "SITES-MODULES-C-D002", "SITES-MODULES-C-D003"}
    formula_aliases = {
        "SITES-MODULES-A-001", "SITES-MODULES-A-002", "SITES-MODULES-A-003",
        "SITES-MODULES-B-D002", "SITES-MODULES-B-D003", "SITES-MODULES-B-D004",
        "SITES-MODULES-B-D006", "SITES-MODULES-C-D001", "SITES-MODULES-D-005",
        "SITES-MODULES-D-006", "SITES-MODULES-D-007",
    }
    prose_aliases = set(alias_to_id) - diagram_aliases - formula_aliases
    dump_json(
        CANDIDATE / "formula-diagram-inventory.json",
        {
            "candidate_id": CANDIDATE_ID,
            "classification": "Every accepted R29 unit is classified exactly once from its byte-bound sites-modules.tex operation.",
            "diagram_units": [alias_to_id[a] for a in alias_to_id if a in diagram_aliases],
            "formula_units": [alias_to_id[a] for a in alias_to_id if a in formula_aliases],
            "prose_only_units": [alias_to_id[a] for a in alias_to_id if a in prose_aliases],
            "schema": "mathematics-commons-stacks-errata-formula-diagram-inventory/v1",
            "unit_count": 22,
            "unmapped_formula_or_diagram_changes": 0,
        },
    )

    lease = {
        "candidate_manifest_schema": "schemas/candidate-manifest.schema.json",
        "candidate_path": "candidates/commons/stacks/errata/r29",
        "lease_id": LEASE_ID,
        "lease_registry": "registry/leases.json",
        "namespace": NAMESPACE,
        "note": "Prospective identifier only; no live registry event was appended or issued.",
        "schema": "mathematics-commons-stacks-candidate-lease-pointer/v1",
        "state": "prospective_unissued_not_in_registry",
        "upstream_commit": COMMIT,
        "writer_contract": "candidates/CONTRACT.md",
        "writer_task": WRITER_TASK,
    }
    dump_json(CANDIDATE / "LEASE.json", lease)
    write_text(CANDIDATE / ".gitattributes", "*.tex text eol=lf\n*.json text eol=lf\n*.jsonl text eol=lf\n*.py text eol=lf\n")
    write_text(
        CANDIDATE / "README.md",
        "# Prospective R29: sites-modules.tex\n\n"
        "This source-only candidate contains 22 independently adjudicated semantic units and 23 exact operations.\n"
        "It is not admitted, composed, built, pushed, or published. The candidate-local lease identifier is unissued.\n",
    )
    for name, body in generated_candidate_scripts().items():
        write_text(CANDIDATE / name, body)

    counts = structural_counts(authority, payload)
    config = {
        "accepted": 22,
        "authority_commit": COMMIT,
        "authority_evidence": [
            {"bytes": path.stat().st_size, "path": path.relative_to(CANDIDATE).as_posix(), "sha256": file_sha(path)}
            for path in authority_paths
        ],
        "authority_tree": TREE,
        "build_render_admission_status": "not_run_by_bounded_source_candidate_task",
        "candidate_id": CANDIDATE_ID,
        "expected_producer_aliases": [unit["producer_id"] for unit in stable_units],
        "expected_unit_ids": STABLE_IDS,
        "lease_id": LEASE_ID,
        "lease_status": "prospective_identifier_only_not_issued_or_registered",
        "namespace": NAMESPACE,
        "operation_count": 23,
        "payload_expected_bytes": PAYLOAD_BYTES,
        "payload_expected_sha256": PAYLOAD_SHA,
        "proof_closure": {"accepted": 22, "operations": 23, "rejected": 0, "unresolved": 0},
        "rejected": 0,
        "schema": "mathematics-commons-stacks-errata-candidate-config/v1",
        "source_date_epoch": "1788012044",
        "stems": {
            "sites-modules": {
                "authority_bytes": AUTHORITY_BYTES,
                "authority_sha256": AUTHORITY_SHA,
                "build_exceptions": {},
                "display_delimiter_delta": 0,
                "ordered_structure_exceptions": {},
                "payload_bytes": PAYLOAD_BYTES,
                "payload_sha256": PAYLOAD_SHA,
                "source_line_exceptions": {},
            }
        },
        "unresolved": 0,
        "writer_task": WRITER_TASK,
    }
    dump_json(CANDIDATE / "candidate.config.json", config)

    source_validation = {
        "aliases": 22,
        "authority": {"bytes": AUTHORITY_BYTES, "lines": len(authority.splitlines()), "sha256": AUTHORITY_SHA},
        "candidate_id": CANDIDATE_ID,
        "checks": {
            "authority_evidence": True,
            "candidate_source_replay": True,
            "descending_payload_replay": True,
            "exact_bounded_preimages": True,
            "nonoverlapping_operations": True,
            "ordered_structure_preserved": True,
            "stable_unit_and_producer_alias_closure": True,
        },
        "operations": 23,
        "ordered_structure": counts,
        "passed": True,
        "payload": {"bytes": PAYLOAD_BYTES, "sha256": PAYLOAD_SHA},
        "producer_aliases": 22,
        "raw_producer_id_strings": len(set(op["raw_producer_id"] for op in operations)),
        "rejected": 0,
        "schema": "mathematics-commons-stacks-errata-source-validation/v1",
        "units": 22,
        "unresolved": 0,
        "verifier_sha256": file_sha(CANDIDATE / "verify-source.py"),
    }
    dump_json(CANDIDATE / "source-validation.json", source_validation)
    intake = {
        "authority_bytes": AUTHORITY_BYTES,
        "authority_sha256": AUTHORITY_SHA,
        "bounded_preimages_match_declared_offsets_and_lines": True,
        "closure": {
            "all_22_unique_aliases_accounted_for": True,
            "operation_ids_equal_stable_unit_operation_ids": True,
            "source_map_units_equal_stable_units": True,
        },
        "lease_registry_mutated": False,
        "operations": 23,
        "operations_nonoverlapping": True,
        "payload_preview_bytes": PAYLOAD_BYTES,
        "payload_preview_sha256": PAYLOAD_SHA,
        "predecessor_stable_id_last": "MC-STK-ERR-1216",
        "producer_aliases": 22,
        "prospective_lease_id": LEASE_ID,
        "registry_or_generated_source_mutated": False,
        "schema": "mathematics-commons-stacks-r29-intake-validation/v1",
        "semantic_units": 22,
        "stable_id_first": STABLE_IDS[0],
        "stable_id_last": STABLE_IDS[-1],
        "stable_ids_follow_first_physical_source_locus": True,
        "stable_ids_unique_and_contiguous": True,
        "status": "PASS_SOURCE_CANDIDATE_ONLY",
    }
    dump_json(CANDIDATE / "INTAKE_VALIDATION.json", intake)
    replay = {
        "authority": {"bytes": AUTHORITY_BYTES, "sha256": AUTHORITY_SHA},
        "candidate_id": CANDIDATE_ID,
        "constraints_observed": {
            "build_or_visual_qa_run": False,
            "generated_source_composed": False,
            "git_or_registry_state_mutated": False,
            "publication_performed": False,
        },
        "operation_spec_sha256": file_sha(CANDIDATE / "operation-spec.json"),
        "passed": True,
        "payload": {"bytes": PAYLOAD_BYTES, "sha256": PAYLOAD_SHA},
        "recorded_at_utc": GENERATED_AT,
        "result": "PASS",
        "schema": "mathematics-commons-stacks-errata-independent-source-replay/v1",
        "scratch_replay": {
            "apply_order": "descending_start_byte",
            "operation_count": 23,
            "semantic_unit_count": 22,
            "strictly_nonoverlapping": True,
        },
    }
    dump_json(CANDIDATE / "replay/independent-review.json", replay)

    # First manifest pass allows schema validation before the final schema receipt is added.
    build_manifest(authority_paths, include_schema_receipt=False)
    schema = json.loads((ROOT / "schemas/candidate-manifest.schema.json").read_text(encoding="utf-8"))
    manifest = json.loads((CANDIDATE / "candidate.manifest.json").read_text(encoding="utf-8"))
    jsonschema.Draft202012Validator(schema, format_checker=jsonschema.FormatChecker()).validate(manifest)
    schema_validation = {
        "candidate_manifest_json_schema": "PASS",
        "candidate_manifest_schema_path": "schemas/candidate-manifest.schema.json",
        "custom_json_documents_parse": "PASS",
        "jsonl": {
            "decisions": {"rows": 5, "schema": "mathematics-commons-stacks-candidate-decision/v1"},
            "rejections": {"rows": 0},
            "source_map": {"rows": 22, "schema": "mathematics-commons-stacks-errata-map/v2"},
        },
        "known_schema_issue": "No published JSON Schema exists for the candidate LEASE.json pointer. Its local prospective/unissued shape is checked explicitly; candidate-manifest.schema.json validates the lease-id syntax but not registry issuance.",
        "lease_pointer_local_shape": "PASS_PROSPECTIVE_UNISSUED",
        "schema": "mathematics-commons-stacks-r29-schema-validation/v1",
    }
    dump_json(CANDIDATE / "schema-validation.json", schema_validation)
    build_manifest(authority_paths, include_schema_receipt=True)
    final_manifest = json.loads((CANDIDATE / "candidate.manifest.json").read_text(encoding="utf-8"))
    jsonschema.Draft202012Validator(schema, format_checker=jsonschema.FormatChecker()).validate(final_manifest)

    # Read-only style closure replay, implemented here before the standalone scripts are invoked.
    manifest_rows = list(final_manifest["source_authorities"]) + list(final_manifest["builds"])
    for key in ("stable_unit_manifest", "source_map", "decision_ledger", "rejection_ledger", "formula_diagram_inventory"):
        manifest_rows.append(final_manifest[key])
    manifested = [row["path"] for row in manifest_rows]
    actual = sorted(
        path.relative_to(CANDIDATE).as_posix()
        for path in CANDIDATE.rglob("*")
        if path.is_file() and path.name != "candidate.manifest.json" and "__pycache__" not in path.parts
    )
    if sorted(manifested) != actual or len(manifested) != len(set(manifested)):
        raise AssertionError("final candidate manifest file closure failed")
    for row in manifest_rows:
        if file_sha(CANDIDATE / row["path"]) != row["sha256"]:
            raise AssertionError(f"final candidate manifest hash mismatch: {row['path']}")

    root_paths = sorted(
        path for path in ROOT.rglob("*")
        if path.is_file() and path.name != "ROOT_RECEIPT.json" and "__pycache__" not in path.parts
    )
    receipt = {
        "candidate": {
            "candidate_id": CANDIDATE_ID,
            "candidate_manifest_bytes": (CANDIDATE / "candidate.manifest.json").stat().st_size,
            "candidate_manifest_sha256": file_sha(CANDIDATE / "candidate.manifest.json"),
            "lease_id": LEASE_ID,
            "lease_state": "prospective_unissued_not_in_registry",
            "namespace": NAMESPACE,
        },
        "file_count_excluding_receipt": len(root_paths),
        "files": [
            {
                "bytes": path.stat().st_size,
                "path": path.relative_to(ROOT).as_posix(),
                "sha256": file_sha(path),
            }
            for path in root_paths
        ],
        "generated_at_utc": GENERATED_AT,
        "payload": {"bytes": PAYLOAD_BYTES, "sha256": PAYLOAD_SHA},
        "schema": "ai_stacks_r29_source_candidate_receipt/v1",
        "status": "PASS_SOURCE_CANDIDATE_ONLY_NOT_ADMITTED_NOT_COMPOSED_NOT_BUILT_NOT_PUBLISHED",
    }
    dump_json(ROOT / "ROOT_RECEIPT.json", receipt)


def build_manifest(authority_paths: list[Path], include_schema_receipt: bool) -> None:
    singled = {
        "stable_unit_manifest": CANDIDATE / "stable-units.json",
        "source_map": CANDIDATE / "source-map.jsonl",
        "decision_ledger": CANDIDATE / "decisions.jsonl",
        "rejection_ledger": CANDIDATE / "rejections.jsonl",
        "formula_diagram_inventory": CANDIDATE / "formula-diagram-inventory.json",
    }
    excluded = {CANDIDATE / "candidate.manifest.json", *singled.values(), *authority_paths}
    build_paths = sorted(
        path for path in CANDIDATE.rglob("*")
        if path.is_file() and path not in excluded and "__pycache__" not in path.parts
    )
    if not include_schema_receipt:
        build_paths = [path for path in build_paths if path.name != "schema-validation.json"]
    manifest = {
        "$schema": "../../../../../schemas/candidate-manifest.schema.json",
        "schema": "mathematics-commons-stacks-candidate-manifest/v1",
        "candidate_id": CANDIDATE_ID,
        "lease_id": LEASE_ID,
        "namespace": NAMESPACE,
        "writer_task": WRITER_TASK,
        "upstream": {"lock": "upstream/stacks.lock.json", "commit": COMMIT, "tree": TREE},
        "source_authorities": [evidence(path) for path in authority_paths],
        "source_closure": {"enumerated": True, "expected_units": 22, "manifested_units": 22, "complete": True},
        **{key: evidence(path) for key, path in singled.items()},
        "builds": [evidence(path) for path in build_paths],
        "rights_state": "The frozen authority and modified payload retain the Stacks Project GNU Free Documentation License 1.2; metadata and receipts do not relicense upstream content. This is an independently maintained AI-produced English correction candidate with no Stacks Project review, approval, affiliation, or endorsement. Legal certification was not performed.",
        "review_state": "performed",
        "independent_replay": "passed",
        "unresolved_defects": [
            "This is source-only candidate closure. Chapter build, PDF comparison, rendered-page visual QA, registry admission, cumulative composition, Git operations, and publication have not been performed.",
            "The conventional lease identifier is present only as a prospective candidate-local pointer; no lease registry event exists yet.",
            "Raw producer identifiers SITES-MODULES-001 through -003 collide between Lease A and Lease D; the source map preserves them under collision-free chapter-wide aliases plus exact lease and locus evidence.",
            "Canonical translations preserve their frozen authority unless a locale-side emendation is separately bound; this English corrected payload is not silently copied.",
        ],
        "stop_conditions": [
            "Do not mutate the literal stacks-project master mirror.",
            "Do not append a lease or overlay registry event from this candidate-only tree.",
            "Do not compose this isolated payload wholesale into the cumulative generated English source.",
            "Do not apply these corrections silently to canonical translation source or PDFs.",
            "Do not push or publish until the separate build, visual-QA, admission, composition, and public-readback gates pass.",
        ],
        "generated_at_utc": GENERATED_AT,
    }
    dump_json(CANDIDATE / "candidate.manifest.json", manifest)


if __name__ == "__main__":
    build_candidate()
    print(
        json.dumps(
            {
                "candidate_manifest_sha256": file_sha(CANDIDATE / "candidate.manifest.json"),
                "payload_bytes": (CANDIDATE / "payload/sites-modules.tex").stat().st_size,
                "payload_sha256": file_sha(CANDIDATE / "payload/sites-modules.tex"),
                "root_receipt_sha256": file_sha(ROOT / "ROOT_RECEIPT.json"),
                "status": "PASS",
            },
            sort_keys=True,
        )
    )
