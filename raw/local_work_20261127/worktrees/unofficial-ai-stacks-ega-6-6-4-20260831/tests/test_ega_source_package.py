from __future__ import annotations

import copy
import csv
import hashlib
import io
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest import mock

from tools import build_errata_preservation_package as package


def run_git(root: Path, *args: str) -> str:
    completed = subprocess.run(
        ["git", "-C", str(root), *args],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    return completed.stdout.decode("utf-8").strip()


def write(root: Path, logical: str, data: bytes) -> None:
    path = root / logical
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def commit_all(root: Path, message: str) -> str:
    run_git(root, "add", "--all", "--", ".")
    run_git(root, "commit", "-m", message)
    return run_git(root, "rev-parse", "HEAD")


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest().upper()


def csv_bytes(fieldnames: tuple[str, ...], rows: list[dict[str, str]]) -> bytes:
    output = io.StringIO(newline="")
    writer = csv.DictWriter(output, fieldnames=fieldnames, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return output.getvalue().encode("utf-8")


def bare(identity: dict[str, object]) -> dict[str, object]:
    return {key: identity[key] for key in ("bytes", "sha256", "git_blob")}


class EgaSourcePackageProfileTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls._temporary = tempfile.TemporaryDirectory()
        cls.root = Path(cls._temporary.name)
        run_git(cls.root, "init", "--initial-branch=main")
        run_git(cls.root, "config", "user.name", "Package Test")
        run_git(cls.root, "config", "user.email", "package-test@example.invalid")
        run_git(cls.root, "config", "commit.gpgSign", "false")

        statement = (
            b"\\begin{lemma}\n"
            b"\\label{lemma-quasi-compact-preserved-base-change}\n"
            b"A quasi-compact morphism remains quasi-compact after base change.\n"
            b"\\end{lemma}\n"
        )
        cls.base_proof = b"\\begin{proof}\nOmitted.\n\\end{proof}\n"
        cls.content_proof = (
            b"\\begin{proof}\n"
            b"Choose affine covers. Their finitely many affine pullbacks cover "
            b"each inverse image, hence the base change is quasi-compact.\n"
            b"\\end{proof}\n"
        )
        cls.prefix = b"% before\n"
        cls.suffix = b"% after\n"
        cls.base_block = statement + cls.base_proof
        cls.content_block = statement + cls.content_proof
        cls.statement = statement
        write(cls.root, "schemes.tex", cls.prefix + cls.base_block + cls.suffix)

        ledger_base_rows: dict[str, list[dict[str, str]]] = {}
        dec_contract = package.EGA_SOURCE_LEDGER_CONTRACTS["ega/dec.csv"]
        ledger_base_rows["ega/dec.csv"] = [
            {
                "decision_id": f"D{number:06d}",
                "subject_id": f"ega:base.{number}",
                "action": "preserve",
                "state": "active",
                "evidence": "baseline",
                "supersedes": "",
                "rationale": "baseline",
            }
            for number in range(1, 329)
        ]

        smap_contract = package.EGA_SOURCE_LEDGER_CONTRACTS["ega/smap.csv"]
        smap_rows: list[dict[str, str]] = []
        active_index = 0
        for number in range(1, 1250):
            inactive = number <= 7
            if not inactive:
                active_index += 1
            tagged = inactive or active_index <= 1229
            official_tag = (
                f"T{((max(active_index, 1) - 1) % 349):03d}" if tagged else ""
            )
            smap_rows.append(
                {
                    "edge_id": f"S{number:06d}",
                    "source_unit": f"ega:base.{((max(active_index, 1) - 1) % 417) + 1}",
                    "source_part": "baseline",
                    "authority_state": "french_admitted",
                    "source_receipt": "baseline.json",
                    "source_receipt_sha256": "A" * 64,
                    "stacks_commit": package.EGA_SOURCE_AUTHORITY["official_stacks_commit"],
                    "stacks_file": "schemes.tex",
                    "stacks_label": f"baseline-{number}",
                    "official_tag": official_tag,
                    "relation": "equivalent" if 1 <= active_index <= 61 else "split",
                    "review_state": "reviewed_existing",
                    "coverage_claim": (
                        "full_statement" if 1 <= active_index <= 61 else "component"
                    ),
                    "evidence": "baseline",
                    "decision_id": "D000001",
                    "notes": "",
                    "supersedes": (
                        " ".join(f"S{value:06d}" for value in range(1, 8))
                        if number == 8 else ""
                    ),
                }
            )
        ledger_base_rows["ega/smap.csv"] = smap_rows

        resid_contract = package.EGA_SOURCE_LEDGER_CONTRACTS["ega/resid.csv"]
        resid_rows: list[dict[str, str]] = []
        active_index = 0
        for number in range(1, 826):
            inactive = number <= 25
            if not inactive:
                active_index += 1
            status = (
                "open_gap" if 1 <= active_index <= 12
                else "integrated_local_mirror" if 13 <= active_index <= 25
                else "covered_derived"
            )
            resid_rows.append(
                {
                    "residual_id": f"R{number:06d}",
                    "source_unit": f"ega:base.{max(active_index, 1)}",
                    "kind": "baseline",
                    "status": status,
                    "evidence": "baseline",
                    "disposition": "baseline",
                    "decision_id": "D000001",
                    "supersedes": (
                        " ".join(f"R{value:06d}" for value in range(1, 26))
                        if number == 26 else ""
                    ),
                }
            )
        ledger_base_rows["ega/resid.csv"] = resid_rows

        agent_contract = package.EGA_SOURCE_LEDGER_CONTRACTS["ega/agent.csv"]
        ledger_base_rows["ega/agent.csv"] = [
            {
                "run_id": f"A{number:06d}",
                "task_id": f"/baseline/{number}",
                "model": "test",
                "thinking": "test",
                "scope": "baseline",
                "status": "completed",
                "duration_ms": "1",
                "returned": "baseline",
                "owner_check": "baseline",
                "disposition": "baseline",
                "writes": "none",
            }
            for number in range(1, 257)
        ]
        for path, rows in ledger_base_rows.items():
            contract = package.EGA_SOURCE_LEDGER_CONTRACTS[path]
            write(cls.root, path, csv_bytes(contract["fieldnames"], rows))
        write(cls.root, "ega/README.md", b"# EGA baseline\n")
        write(cls.root, "ega/check.py", b"# baseline checker\n")
        write(cls.root, "ega/scope.json", b'{"reviewed_source_slices": {}}\n')
        write(
            cls.root,
            "ega/issues.csv",
            csv_bytes(("issue_id",), [{"issue_id": f"I{n:06d}"} for n in range(1, 103)]),
        )
        write(
            cls.root,
            "ega/units.csv",
            csv_bytes(("unit_id",), [{"unit_id": f"U{n:06d}"} for n in range(1, 9586)]),
        )
        for path in ("preamble.tex", "chapters.tex", "sample.tex"):
            write(cls.root, path, f"unchanged:{path}\n".encode())
        write(cls.root, "my.bib", b"@misc{x}\n")
        write(
            cls.root,
            "tags/tags",
            b"01K5,schemes-lemma-quasi-compact-preserved-base-change\n",
        )
        write(cls.root, "ai-integrated/registry/overlays.json", b"[]\n")
        write(cls.root, "validation/composition-current.json", b"{}\n")
        write(cls.root, "tools/build_fixed_point.py", b"# fixed builder\n")
        cls.writer_path = "tools/write_ega_source_checkpoint.py"
        cls.writer_test_path = "tests/test_ega_source_checkpoint.py"
        writer_bytes = b"# checkpoint writer\n"
        writer_test_bytes = b"# checkpoint tests\n"
        write(cls.root, cls.writer_path, writer_bytes)
        write(cls.root, cls.writer_test_path, writer_test_bytes)
        cls.historical_commit = commit_all(cls.root, "historical base")
        write(cls.root, "baseline-marker.txt", b"actual integration base\n")
        cls.base_commit = commit_all(cls.root, "base")
        cls.base_tree = run_git(cls.root, "rev-parse", "HEAD^{tree}")

        def path_identity(path: str) -> dict[str, object]:
            raw = (cls.root / path).read_bytes()
            return {"path": path, "bytes": len(raw), "sha256": sha(raw)}

        preimages = [path_identity(path) for path in package.EGA_SOURCE_IMPLEMENTATION_SURFACES]

        write(cls.root, "schemes.tex", cls.prefix + cls.content_block + cls.suffix)
        write(cls.root, "ega/README.md", b"# EGA baseline\n\nEGA I 6.6.4 integrated.\n")
        write(cls.root, "ega/check.py", b"# baseline checker\n# 6.6.4\n")
        source_slice = {
            "root_proof_completion": {
                "path": package.EGA_SOURCE_ROOT_PATH,
                "label": package.EGA_SOURCE_UNIT["label"],
                "official_tag": package.EGA_SOURCE_UNIT["official_tag"],
                "statement_changed": False,
                "dependencies": package.EGA_SOURCE_UNIT["dependencies"],
                "proof_bytes": len(cls.content_proof),
                "proof_sha256": sha(cls.content_proof),
            }
        }
        write(
            cls.root,
            "ega/scope.json",
            (json.dumps({"reviewed_source_slices": {"ega:I.6.6.4": source_slice}}) + "\n").encode(),
        )

        appended_rows = {
            "ega/dec.csv": [{
                "decision_id": "D000329", "subject_id": "ega:I.6.6.4",
                "action": "complete_01K5_proof", "state": "active",
                "evidence": "01K5 01K4 01JS D000300 D000269", "supersedes": "",
                "rationale": "bounded source completion",
            }],
            "ega/smap.csv": [],
            "ega/resid.csv": [],
            "ega/agent.csv": [{
                "run_id": "A000257", "task_id": "/root/ega_6_6_4_preparation",
                "model": "test", "thinking": "test", "scope": "EGA I 6.6.4",
                "status": "completed", "duration_ms": "1",
                "returned": "D000329 S001250-S001259 R000826-R000829",
                "owner_check": "bounded", "disposition": "accepted",
                "writes": "|".join(package.EGA_SOURCE_EXPECTED_WRITE_BOUNDARY),
            }],
        }
        for number in range(1250, 1260):
            is_root = number == 1253
            appended_rows["ega/smap.csv"].append({
                "edge_id": f"S{number:06d}", "source_unit": "ega:I.6.6.4",
                "source_part": f"component {number}", "authority_state": "french_admitted",
                "source_receipt": "F37ZW.json", "source_receipt_sha256": "B" * 64,
                "stacks_commit": package.EGA_SOURCE_AUTHORITY["official_stacks_commit"],
                "stacks_file": "schemes.tex",
                "stacks_label": (
                    f"schemes-{package.EGA_SOURCE_UNIT['label']}" if is_root
                    else f"baseline-{number}"
                ),
                "official_tag": package.EGA_SOURCE_UNIT["official_tag"] if is_root else "T000",
                "relation": "split", "review_state": "reviewed_existing",
                "coverage_claim": "component", "evidence": "01K4 01JS",
                "decision_id": "D000329", "notes": "", "supersedes": "",
            })
        for number in range(826, 830):
            appended_rows["ega/resid.csv"].append({
                "residual_id": f"R{number:06d}", "source_unit": "ega:I.6.6.4",
                "kind": "bounded", "status": "covered_derived", "evidence": "D000329",
                "disposition": "integrated", "decision_id": "D000329", "supersedes": "",
            })
        ledger_append_bytes: dict[str, bytes] = {}
        for path, new_rows in appended_rows.items():
            contract = package.EGA_SOURCE_LEDGER_CONTRACTS[path]
            base_raw = csv_bytes(contract["fieldnames"], ledger_base_rows[path])
            content_raw = csv_bytes(contract["fieldnames"], [*ledger_base_rows[path], *new_rows])
            ledger_append_bytes[path] = content_raw[len(base_raw):]
            write(cls.root, path, content_raw)

        cls.implementation_path = (
            "validation/ega-i-6.6.4-semantic-checkpoint-2026-08-31.json"
        )
        cls.review_path = (
            "validation/ega-i-6.6.4-independent-review-2026-08-31.json"
        )
        postimages = [path_identity(path) for path in package.EGA_SOURCE_IMPLEMENTATION_SURFACES]
        append_bindings = []
        for path in package.EGA_SOURCE_LEDGER_CONTRACTS:
            raw = (cls.root / path).read_bytes()
            appended = ledger_append_bytes[path]
            append_bindings.append({
                "path": path, "bytes": len(raw), "sha256": sha(raw),
                "append_bytes": len(appended), "append_sha256": sha(appended),
            })
        implementation = {
            "schema": package.EGA_SOURCE_INPUT_RECEIPT_SCHEMAS["implementation_receipt"][0],
            "status": package.EGA_SOURCE_INPUT_RECEIPT_SCHEMAS["implementation_receipt"][1],
            "base_commit": cls.historical_commit,
            "write_boundary": list(package.EGA_SOURCE_EXPECTED_WRITE_BOUNDARY),
            "scope": {
                "source_unit": package.EGA_SOURCE_UNIT["name"],
                "next_source_unit": package.EGA_SOURCE_UNIT["next_source_unit"],
                "proof_completion_tag": "01K5", "decisions": ["D000329"],
                "statement_edges": "S001250-S001259", "residuals": "R000826-R000829",
                "agent_audit": "A000257",
            },
            "preimages": preimages, "postimages": postimages,
            "append_bindings": append_bindings,
            "counts": package.EGA_SOURCE_COUNTS,
            "authority": package.EGA_SOURCE_AUTHORITY,
            "source_slice": source_slice,
        }
        implementation_bytes = (json.dumps(implementation, indent=2) + "\n").encode()
        write(cls.root, cls.implementation_path, implementation_bytes)
        write(
            cls.root,
            cls.review_path,
            (json.dumps({
                "schema": package.EGA_SOURCE_INPUT_RECEIPT_SCHEMAS["independent_review"][0],
                "status": package.EGA_SOURCE_INPUT_RECEIPT_SCHEMAS["independent_review"][1],
                "base_commit": cls.historical_commit,
                "implementation_receipt": {
                    "path": cls.implementation_path,
                    "bytes": len(implementation_bytes),
                    "sha256": sha(implementation_bytes),
                },
                "build_performed": False, "visual_review_performed": False,
                "publication_performed": False,
                "source_unit": package.EGA_SOURCE_UNIT["name"],
                "next_source_unit": package.EGA_SOURCE_UNIT["next_source_unit"],
                "root_source": {
                    "path": package.EGA_SOURCE_ROOT_PATH,
                    "bytes": len(cls.prefix + cls.content_block + cls.suffix),
                    "sha256": sha(cls.prefix + cls.content_block + cls.suffix),
                    "statement_and_tag_01K5_unchanged": True,
                    "only_omitted_proof_replaced": True,
                    "surrounding_bytes_unchanged": True,
                },
            }, indent=2) + "\n").encode(),
        )
        cls.content_commit = commit_all(cls.root, "content")
        cls.content_tree = run_git(cls.root, "rev-parse", "HEAD^{tree}")

        cls.checkpoint_path = package.EGA_SOURCE_CHECKPOINT_PATH

        changed_paths = []
        for path in package.git_changed_paths(
            cls.root, cls.base_commit, cls.content_commit
        ):
            content_identity = package.git_blob_identity(
                cls.root, cls.content_commit, path
            )
            try:
                base_identity = package.git_blob_identity(cls.root, cls.base_commit, path)
            except package.PackageError:
                base_identity = None
            changed_paths.append(
                {
                    "path": path,
                    "change": "added" if base_identity is None else "modified",
                    "base": (
                        None
                        if base_identity is None
                        else {
                            key: base_identity[key]
                            for key in ("bytes", "sha256", "git_blob")
                        }
                    ),
                    "content": {
                        key: content_identity[key]
                        for key in ("bytes", "sha256", "git_blob")
                    },
                }
            )

        root_base = package.git_blob_identity(cls.root, cls.base_commit, "schemes.tex")
        root_content = package.git_blob_identity(
            cls.root, cls.content_commit, "schemes.tex"
        )
        other_root = package.git_root_tex_blobs(cls.root, cls.base_commit)
        other_identities = [
            {"path": path, "git_blob": blob}
            for path, blob in sorted(other_root.items())
            if path != "schemes.tex"
        ]
        tags_base = run_git(cls.root, "rev-parse", f"{cls.base_commit}:tags")
        tags_content = run_git(cls.root, "rev-parse", f"{cls.content_commit}:tags")
        registry_base = run_git(
            cls.root, "rev-parse", f"{cls.base_commit}:ai-integrated/registry"
        )
        registry_content = run_git(
            cls.root, "rev-parse", f"{cls.content_commit}:ai-integrated/registry"
        )

        ledger_appends = []
        for path in package.EGA_SOURCE_LEDGER_CONTRACTS:
            contract = package.EGA_SOURCE_LEDGER_CONTRACTS[path]
            before_identity = package.git_blob_identity(cls.root, cls.base_commit, path)
            after_identity = package.git_blob_identity(cls.root, cls.content_commit, path)
            before = package.git_bytes(
                cls.root, "cat-file", "blob", str(before_identity["git_blob"])
            )
            after = package.git_bytes(
                cls.root, "cat-file", "blob", str(after_identity["git_blob"])
            )
            appended = after[len(before) :]
            ledger_appends.append(
                {
                    "path": path,
                    "id_field": contract["id_field"],
                    "headers": list(contract["fieldnames"]),
                    "row_counts": {
                        "base": contract["prefix_rows"],
                        "appended": len(contract["new_ids"]),
                        "content": contract["prefix_rows"] + len(contract["new_ids"]),
                    },
                    "new_ids": list(contract["new_ids"]),
                    "base": bare(before_identity),
                    "content": bare(after_identity),
                    "append": {"bytes": len(appended), "sha256": sha(appended)},
                    "prefix_byte_identical": True,
                    "ids_contiguous": True,
                    "supersedes_references_strictly_prior": True,
                }
            )

        tags_file_base = package.git_blob_identity(
            cls.root, cls.base_commit, "tags/tags"
        )
        tags_file_content = package.git_blob_identity(
            cls.root, cls.content_commit, "tags/tags"
        )
        composition_base = package.git_blob_identity(
            cls.root, cls.base_commit, "validation/composition-current.json"
        )
        composition_content = package.git_blob_identity(
            cls.root, cls.content_commit, "validation/composition-current.json"
        )
        offset = len(cls.prefix)
        cls.checkpoint = {
            "schema": package.EGA_SOURCE_RECEIPT_SCHEMA,
            "status": "PASS_SOURCE_CHECKPOINT",
            "base": {"commit": cls.base_commit, "tree": cls.base_tree},
            "content": {
                "commit": cls.content_commit,
                "tree": cls.content_tree,
                "parent": cls.base_commit,
            },
            "inputs": {
                "implementation_receipt": package.git_blob_identity(
                    cls.root, cls.content_commit, cls.implementation_path
                ),
                "independent_review": package.git_blob_identity(
                    cls.root, cls.content_commit, cls.review_path
                ),
            },
            "changed_paths": changed_paths,
            "source_unit": {
                **package.EGA_SOURCE_UNIT,
            },
            "authority": package.EGA_SOURCE_AUTHORITY,
            "root_change": {
                "path": "schemes.tex",
                "label": "lemma-quasi-compact-preserved-base-change",
                "official_tag": "01K5",
                "preimage_block": {
                    "offset": offset,
                    "bytes": len(cls.base_block),
                    "sha256": sha(cls.base_block),
                },
                "postimage_block": {
                    "offset": offset,
                    "bytes": len(cls.content_block),
                    "sha256": sha(cls.content_block),
                },
                "proof": {
                    "bytes": len(cls.content_proof),
                    "sha256": sha(cls.content_proof),
                },
                "statement": {
                    "base": {"bytes": len(statement), "sha256": sha(statement)},
                    "content": {"bytes": len(statement), "sha256": sha(statement)},
                    "unchanged": True,
                },
                "outside_block_unchanged": True,
                "base_file": bare(root_base),
                "content_file": bare(root_content),
            },
            "ledger_appends": ledger_appends,
            "unchanged_surfaces": {
                "other_root_tex": {
                    "root_tex_count": len(other_root),
                    "unchanged_count": len(other_identities),
                    "only_changed_path": "schemes.tex",
                    "identity_manifest_sha256": sha(
                        json.dumps(other_identities, sort_keys=True, separators=(",", ":")).encode()
                    ),
                    "identities": other_identities,
                },
                "tags_tree": {
                    "base_git_tree": tags_base,
                    "content_git_tree": tags_content,
                    "unchanged": True,
                },
                "tags_file": {
                    "path": "tags/tags",
                    "base": bare(tags_file_base),
                    "content": bare(tags_file_content),
                    "unchanged": True,
                },
                "registry_tree": {
                    "path": "ai-integrated/registry",
                    "base_git_tree": registry_base,
                    "content_git_tree": registry_content,
                    "unchanged": True,
                },
                "composition_receipt": {
                    "path": "validation/composition-current.json",
                    "base": bare(composition_base),
                    "content": bare(composition_content),
                    "unchanged": True,
                },
            },
            "counts": package.EGA_SOURCE_COUNTS,
            "tooling": {
                "writer": {
                    "path": cls.writer_path,
                    "bytes": len(writer_bytes),
                    "sha256": sha(writer_bytes),
                    "git_blob": package.git_blob_identity(
                        cls.root, cls.content_commit, cls.writer_path
                    )["git_blob"],
                    "committed_at_content": True,
                },
                "tests": [
                    {
                        "path": cls.writer_test_path,
                        "bytes": len(writer_test_bytes),
                        "sha256": sha(writer_test_bytes),
                        "git_blob": package.git_blob_identity(
                            cls.root, cls.content_commit, cls.writer_test_path
                        )["git_blob"],
                        "committed_at_content": True,
                    }
                ],
            },
            "checks": [
                "schema_status",
                "base_content_topology",
                "exact_changed_path_diff",
                "tooling_identities_bound",
                "continuation_is_EGA_I_6_6_5",
                "no_post_content_source_drift_at_generation",
            ],
            "claim": (
                "This source checkpoint does not claim the later build, visual QA, "
                "publication, or public readback gates."
            ),
            "repository_state_contract": {
                "content_commit": cls.content_commit,
                "content_tree": cls.content_tree,
                "required_head_relation": "content_commit_or_receipt_only_metadata_descendant",
                "allowed_changes": [{"path": cls.checkpoint_path, "change": "added"}],
                "validated": True,
            },
            "post_content_metadata_contract": {
                "allowed_changes": [{"path": cls.checkpoint_path, "change": "added"}],
                "source_drift": False,
            },
            "historical_rebind": {
                "implementation_receipt_asserted_base": cls.historical_commit,
                "actual_integration_base": cls.base_commit,
                "historical_base_is_ancestor": True,
                "eight_preimages_byte_identical_at_both_bases": True,
            },
            "scope": {
                "new_reviewed_slice_key": "ega:I.6.6.4",
                "prior_reviewed_slices_preserved": True,
                "new_slice": source_slice,
                "statement_snapshot_recomputed": True,
                "residual_snapshot_recomputed": True,
            },
            "validation_scope": {
                "source_and_review_checkpoint": "PASS",
                "tex_pdf_build": "NOT_CLAIMED_HERE",
                "visual_qa": "NOT_CLAIMED_HERE",
                "publication": "NOT_CLAIMED_HERE",
                "anonymous_public_readback": "NOT_CLAIMED_HERE",
            },
            "readme_change": {
                "path": "ega/README.md",
                "base_file": bare(package.git_blob_identity(
                    cls.root, cls.base_commit, "ega/README.md"
                )),
                "content_file": bare(package.git_blob_identity(
                    cls.root, cls.content_commit, "ega/README.md"
                )),
                "intended_ega_source_branch": {"outside_bytes_unchanged": True},
                "ega_i_6_6_4_insertion": {
                    "preimage_occurrences": 0, "postimage_occurrences": 1,
                    "exactly_once_between_stable_anchors": True,
                    "contained_in_intended_ega_source_branch": True,
                },
            },
            "ledger_semantics": {
                "row_counts": {
                    path: {
                        "base": contract["prefix_rows"],
                        "appended": len(contract["new_ids"]),
                        "content": contract["prefix_rows"] + len(contract["new_ids"]),
                    }
                    for path, contract in package.EGA_SOURCE_LEDGER_CONTRACTS.items()
                },
                "headers_exact": True, "ids_contiguous": True,
                "cross_references_exact": True, "official_tag_joins_unique": True,
                "counts_cross_bound": True,
            },
            "authority_binding": {
                "authority_and_source_slice_exactly_cross_bound": True,
            },
        }
        checkpoint_bytes = (
            json.dumps(cls.checkpoint, indent=2, ensure_ascii=False) + "\n"
        ).encode()
        write(cls.root, cls.checkpoint_path, checkpoint_bytes)
        cls.build_commit = commit_all(cls.root, "tooling and checkpoint")
        cls.build_tree = run_git(cls.root, "rev-parse", "HEAD^{tree}")
        cls.release_commit = cls.build_commit
        cls.release_tree = cls.build_tree
        cls.checkpoint_identity = package.git_blob_identity(
            cls.root, cls.build_commit, cls.checkpoint_path
        )
        normalized_tooling = []
        for path in (cls.writer_path, cls.writer_test_path):
            observed = package.git_blob_identity(cls.root, cls.build_commit, path)
            normalized_tooling.append({**observed, "committed_at_content": True})
        tuple_sha = sha(
            (json.dumps(changed_paths, sort_keys=True, separators=(",", ":")) + "\n")
            .encode()
        )
        cls.build_binding = {
            "schema": package.EGA_SOURCE_RECEIPT_SCHEMA,
            "status": "PASS_SOURCE_CHECKPOINT",
            "receipt": cls.checkpoint_identity,
            "base": {"commit": cls.base_commit, "tree": cls.base_tree},
            "content": {
                "commit": cls.content_commit,
                "tree": cls.content_tree,
                "parent": cls.base_commit,
            },
            "source_unit": {
                key: cls.checkpoint["source_unit"][key]
                for key in sorted(cls.checkpoint["source_unit"])
            },
            "root_change": {
                key: (
                    {nested: value[nested] for nested in sorted(value)}
                    if isinstance(value := cls.checkpoint["root_change"][key], dict)
                    else value
                )
                for key in sorted(cls.checkpoint["root_change"])
            },
            "implementation_receipt": package.git_blob_identity(
                cls.root, cls.content_commit, cls.implementation_path
            ),
            "independent_review": package.git_blob_identity(
                cls.root, cls.content_commit, cls.review_path
            ),
            "tooling": {
                "writer": normalized_tooling[0],
                "tests": normalized_tooling[1:],
            },
            "changed_path_count": len(changed_paths),
            "changed_paths_tuple_sha256": tuple_sha,
            "protected_content_path_count": 0,
            "protected_content_paths_tuple_sha256": "",
            "post_content": {
                "head_commit": cls.build_commit,
                "head_tree": cls.build_tree,
                "changed_paths": package.git_changed_paths(
                    cls.root, cls.content_commit, cls.build_commit
                ),
                "source_paths_unchanged": True,
            },
            "checks": [
                "checkpoint_raw_bytes_and_git_blob_exact",
                "base_to_content_diff_exact",
                "implementation_and_review_inputs_exact",
                "immutable_receipt_schemas_statuses_and_roles_exact",
                "root_statement_proof_and_outside_block_recomputed",
                "ledger_prefix_append_and_counts_recomputed",
                "canonical_authority_roles_cross_bound",
                "pre_content_tools_tracked_clean_and_hash_exact",
                "post_content_suffix_checkpoint_receipt_only",
                "typed_protected_input_inventory_exact",
            ],
        }
        protected_paths = set(
            package.git_root_tex_blobs(cls.root, cls.content_commit)
        ) | {row["path"] for row in changed_paths}
        protected = [
            package.git_blob_identity(cls.root, cls.content_commit, path)
            for path in sorted(protected_paths)
        ]
        cls.build_binding["protected_content_path_count"] = len(protected)
        cls.build_binding["protected_content_paths_tuple_sha256"] = sha(
            (json.dumps(protected, sort_keys=True, separators=(",", ":")) + "\n").encode()
        )
        protected_roles = {
            "changed_dossier": sum(
                1
                for row in changed_paths
                if row["path"].startswith("ega/")
            ),
            "implementation_receipt": 1,
            "independent_review": 1,
            "root_source": 1,
            "unchanged_root_tex": len(protected) - len(changed_paths),
        }
        protected_roles = {
            role: count for role, count in protected_roles.items() if count > 0
        }
        cls.build_binding["protected_input_count"] = sum(protected_roles.values())
        cls.build_binding["protected_input_roles"] = protected_roles
        cls.build_binding["protected_input_tuple_sha256"] = sha(
            (json.dumps(protected, sort_keys=True, separators=(",", ":")) + "\n").encode()
        )
        cls.build_binding["external_authority_inputs"] = [
            {
                "role": role,
                "path": cls.checkpoint["authority"][f"{prefix}_path"],
                "commit": cls.checkpoint["authority"][f"{prefix}_commit"],
                "bytes": 1,
                "sha256": cls.checkpoint["authority"][f"{prefix}_full_sha256"],
                "slice_bytes": 1,
                "slice_sha256": cls.checkpoint["authority"][f"{prefix}_slice_sha256"],
                "external_recheck": "unavailable_with_receipt_binding",
            }
            for prefix, role in (
                ("french", "canonical_french_authority"),
                ("english", "english_discovery_reference"),
            )
        ]
        cls.build_receipt = {
            "source": {"commit": cls.build_commit, "tree": cls.build_tree},
            "source_checkpoint": cls.build_binding,
            "builder": {"path": "tools/build_fixed_point.py"},
            "composition": {"receipt": "validation/composition-current.json"},
            "build": {"stems": ["schemes"]},
        }

        run_git(cls.root, "checkout", "--detach", cls.build_commit)
        write(cls.root, "sample.tex", b"post-build source drift\n")
        cls.bad_release_commit = commit_all(cls.root, "bad post-build TeX")
        run_git(cls.root, "checkout", "--detach", cls.build_commit)
        write(cls.root, "schemes.tex", b"post-build root source drift\n")
        cls.source_drift_commit = commit_all(cls.root, "bad root source drift")
        run_git(cls.root, "checkout", "--detach", cls.build_commit)
        write(cls.root, "ega/README.md", b"post-build dossier drift\n")
        cls.dossier_drift_commit = commit_all(cls.root, "bad dossier drift")
        run_git(cls.root, "checkout", "--detach", cls.build_commit)
        write(cls.root, cls.implementation_path, b"{}\n")
        cls.input_receipt_drift_commit = commit_all(cls.root, "bad input receipt drift")
        run_git(cls.root, "checkout", "--detach", cls.build_commit)
        cls.supplemental_receipt_path = (
            "validation/ega-i-6.6.4-supplemental-validation.json"
        )
        write(cls.root, cls.supplemental_receipt_path, b'{"schema":"supplemental/v1"}\n')
        cls.supplemental_receipt_commit = commit_all(
            cls.root, "caller-supplied receipt must not authorize mutation"
        )
        run_git(cls.root, "checkout", "--detach", cls.build_commit)

    @classmethod
    def tearDownClass(cls) -> None:
        cls._temporary.cleanup()

    def validate(self, **overrides: object) -> dict[str, object]:
        arguments = {
            "checkpoint_receipt_identity": self.checkpoint_identity,
            "build_commit": self.build_commit,
            "release_commit": self.release_commit,
            "build_source_checkpoint": self.build_binding,
        }
        arguments.update(overrides)
        return package.validate_ega_source_checkpoint_receipt(
            self.root, self.checkpoint, **arguments
        )

    def test_valid_exact_source_checkpoint(self) -> None:
        result = self.validate()
        self.assertEqual(result["status"], "PASS")
        self.assertFalse(result["source_drift"])
        self.assertEqual(result["source_unit"]["next_source_unit"], "EGA I 6.6.5")

    def test_source_profile_dispatches_and_checks_build_critical_blobs(self) -> None:
        result = package.validate_release_source_binding(
            self.root,
            release_commit=self.release_commit,
            release_tree=self.release_tree,
            build_receipt=self.build_receipt,
            profile=package.EGA_SOURCE_PROFILE,
            checkpoint_receipt=self.checkpoint,
            checkpoint_receipt_identity=self.checkpoint_identity,
        )
        self.assertEqual(result["profile"], package.EGA_SOURCE_PROFILE)
        self.assertEqual(result["build_relevant_intervening_changes"], 0)

    def test_stale_build_source_checkpoint_binding_is_rejected(self) -> None:
        stale = copy.deepcopy(self.build_binding)
        stale["content"]["commit"] = self.base_commit
        with self.assertRaisesRegex(package.PackageError, "binding is not exact"):
            self.validate(build_source_checkpoint=stale)

    def test_protected_content_count_and_hash_are_builder_exact(self) -> None:
        for field in (
            "protected_content_path_count",
            "protected_content_paths_tuple_sha256",
        ):
            stale = copy.deepcopy(self.build_binding)
            stale[field] = 0 if field.endswith("count") else "0" * 64
            with self.subTest(field=field), self.assertRaisesRegex(
                package.PackageError, "binding is not exact"
            ):
                self.validate(build_source_checkpoint=stale)

    def test_exact_ledger_contract_is_enforced(self) -> None:
        missing = copy.deepcopy(self.checkpoint)
        missing["ledger_appends"] = missing["ledger_appends"][:-1]
        with self.assertRaisesRegex(package.PackageError, "four ledger"):
            package.validate_ega_source_checkpoint_receipt(
                self.root, missing,
                checkpoint_receipt_identity=self.checkpoint_identity,
                build_commit=self.build_commit, release_commit=self.release_commit,
                build_source_checkpoint=self.build_binding,
            )
        altered = copy.deepcopy(self.checkpoint)
        altered["ledger_appends"][0]["new_ids"] = ["D999999"]
        with self.assertRaisesRegex(package.PackageError, "ledger contract"):
            package.validate_ega_source_checkpoint_receipt(
                self.root, altered,
                checkpoint_receipt_identity=self.checkpoint_identity,
                build_commit=self.build_commit, release_commit=self.release_commit,
                build_source_checkpoint=self.build_binding,
            )

    def test_authority_counts_and_history_are_exact(self) -> None:
        mutations = (
            ("authority", lambda value: value["authority"].update(extra="bad")),
            ("counts", lambda value: value["counts"].update(decisions=330)),
            ("historical", lambda value: value["historical_rebind"].update(
                implementation_receipt_asserted_base=self.base_commit
            )),
        )
        for label, mutate in mutations:
            altered = copy.deepcopy(self.checkpoint)
            mutate(altered)
            with self.subTest(label=label), self.assertRaises(package.PackageError):
                package.validate_ega_source_checkpoint_receipt(
                    self.root, altered,
                    checkpoint_receipt_identity=self.checkpoint_identity,
                    build_commit=self.build_commit, release_commit=self.release_commit,
                    build_source_checkpoint=self.build_binding,
                )

    def test_source_dossier_and_input_receipt_drift_are_rejected(self) -> None:
        for label, commit in (
            ("source", self.source_drift_commit),
            ("dossier", self.dossier_drift_commit),
            ("immutable receipt", self.input_receipt_drift_commit),
        ):
            with self.subTest(label=label), self.assertRaisesRegex(
                package.PackageError, "content-to-release"
            ):
                self.validate(release_commit=commit)

    def test_archive_only_receipt_cannot_authorize_post_build_mutation(self) -> None:
        with self.assertRaisesRegex(package.PackageError, "post-build release"):
            self.validate(release_commit=self.supplemental_receipt_commit)

    def test_checkpoint_output_contract_is_closed(self) -> None:
        altered = copy.deepcopy(self.checkpoint)
        altered["post_content_metadata_contract"]["allowed_changes"].append(
            {"path": self.supplemental_receipt_path, "change": "added"}
        )
        with self.assertRaisesRegex(package.PackageError, "metadata suffix contract"):
            package.validate_ega_source_checkpoint_receipt(
                self.root, altered,
                checkpoint_receipt_identity=self.checkpoint_identity,
                build_commit=self.build_commit, release_commit=self.release_commit,
                build_source_checkpoint=self.build_binding,
            )

    def test_validation_receipt_paths_fail_closed(self) -> None:
        absolute = self.root / self.checkpoint_path
        with self.assertRaisesRegex(package.PackageError, "repository-relative"):
            package.repository_receipt_input(
                self.root, absolute, role="validation receipt"
            )
        traversing = Path("validation") / ".." / self.checkpoint_path
        with self.assertRaisesRegex(package.PackageError, "parent traversal"):
            package.repository_receipt_input(
                self.root, traversing, role="validation receipt"
            )
        with tempfile.TemporaryDirectory() as temporary:
            external = Path(temporary) / "outside.json"
            external.write_text("{}\n", encoding="utf-8")
            requested = Path("validation/escaped-link.json")
            path_type = type(self.root)
            real_resolve = path_type.resolve

            def resolve(candidate: Path, strict: bool = False) -> Path:
                if candidate == self.root / requested:
                    return external.resolve(strict=strict)
                return real_resolve(candidate, strict=strict)

            with mock.patch.object(path_type, "resolve", resolve):
                with self.assertRaisesRegex(package.PackageError, "escapes"):
                    package.repository_receipt_input(
                        self.root,
                        requested,
                        role="validation receipt",
                    )

    def test_source_readme_validation_bullets_stay_in_validation_section(self) -> None:
        data = package.build_readme(
            profile=package.EGA_SOURCE_PROFILE,
            display_label="EGA-I-6.6.4",
            commit=self.release_commit,
            tree=self.release_tree,
            source_name="source.zip", pdf_name="pdfs.zip",
            validation_name="validation.zip",
            artifacts=[{"pages": 1, "bytes": 10}],
            receipt_names=["build.json"], official_baseline=None,
            source_redacted_members=0, source_redaction_count=0,
            semantic_scope={
                "closed": package.EGA_SOURCE_UNIT["name"],
                "continuation": package.EGA_SOURCE_UNIT["next_source_unit"],
                "label": package.EGA_SOURCE_UNIT["label"],
                "official_tag": package.EGA_SOURCE_UNIT["official_tag"],
            },
        ).decode("utf-8")
        validation = data.index("## Validation")
        exact_diff = data.index("- the exact base-to-content Git diff")
        frozen = data.index("- the mathematical content was byte-identical")
        files = data.index("## Files")
        self.assertLess(validation, exact_diff)
        self.assertLess(exact_diff, frozen)
        self.assertLess(frozen, files)

    def test_preproof_build_profile_without_schemes_is_rejected(self) -> None:
        stale_build = copy.deepcopy(self.build_receipt)
        stale_build["build"]["stems"] = ["sample"]
        with self.assertRaisesRegex(package.PackageError, "fresh fixed-point schemes"):
            package.validate_release_source_binding(
                self.root,
                release_commit=self.release_commit,
                release_tree=self.release_tree,
                build_receipt=stale_build,
                profile=package.EGA_SOURCE_PROFILE,
                checkpoint_receipt=self.checkpoint,
                checkpoint_receipt_identity=self.checkpoint_identity,
            )

    def test_missing_declared_changed_path_is_rejected(self) -> None:
        altered = copy.deepcopy(self.checkpoint)
        altered["changed_paths"] = altered["changed_paths"][:-1]
        with self.assertRaisesRegex(package.PackageError, "exact Git diff"):
            package.validate_ega_source_checkpoint_receipt(
                self.root,
                altered,
                checkpoint_receipt_identity=self.checkpoint_identity,
                build_commit=self.build_commit,
                release_commit=self.release_commit,
                build_source_checkpoint=self.build_binding,
            )

    def test_registry_path_injection_is_rejected(self) -> None:
        with self.assertRaisesRegex(package.PackageError, "registry, tags"):
            package.validate_ega_source_path(
                "ai-integrated/registry/overlays.json"
            )

    def test_undeclared_root_tex_is_rejected(self) -> None:
        with self.assertRaisesRegex(package.PackageError, "undeclared root TeX"):
            package.validate_ega_source_path(
                "algebra.tex"
            )

    def test_post_build_tex_change_is_rejected(self) -> None:
        with self.assertRaisesRegex(
            package.PackageError, "(?:post-build release|content-to-release)"
        ):
            self.validate(release_commit=self.bad_release_commit)

    def test_semantic_checkpoint_cannot_enter_source_profile(self) -> None:
        altered = copy.deepcopy(self.checkpoint)
        altered["schema"] = package.EGA_SEMANTIC_RECEIPT_SCHEMA
        with self.assertRaisesRegex(package.PackageError, "unsupported schema"):
            package.validate_ega_source_checkpoint_receipt(
                self.root,
                altered,
                checkpoint_receipt_identity=self.checkpoint_identity,
                build_commit=self.build_commit,
                release_commit=self.release_commit,
                build_source_checkpoint=self.build_binding,
            )


if __name__ == "__main__":
    unittest.main()
