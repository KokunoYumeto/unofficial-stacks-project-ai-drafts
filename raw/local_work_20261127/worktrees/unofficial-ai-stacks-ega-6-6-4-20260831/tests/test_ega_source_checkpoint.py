from __future__ import annotations

import copy
import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from tools import write_ega_source_checkpoint as checkpoint


ROOT = Path(__file__).resolve().parents[1]


def committed_blob(commit: str, path: str) -> bytes:
    return subprocess.run(
        ["git", "show", f"{commit}:{path}"],
        cwd=ROOT,
        check=True,
        capture_output=True,
        timeout=30,
    ).stdout


class EgaSourceCheckpointTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.base_schemes = committed_blob(checkpoint.BASE_COMMIT, "schemes.tex")
        cls.content_schemes = committed_blob(checkpoint.CONTENT_COMMIT, "schemes.tex")
        cls.base_readme = committed_blob(checkpoint.BASE_COMMIT, checkpoint.README_PATH)
        cls.content_readme = committed_blob(checkpoint.CONTENT_COMMIT, checkpoint.README_PATH)
        cls.tags = committed_blob(checkpoint.CONTENT_COMMIT, "tags/tags")

    def test_current_checkpoint_is_exact_and_commit_bound(self) -> None:
        result = checkpoint.build_checkpoint(ROOT)
        self.assertEqual(result["schema"], checkpoint.SCHEMA)
        self.assertEqual(result["status"], checkpoint.STATUS)
        self.assertEqual(result["base"]["commit"], checkpoint.BASE_COMMIT)
        self.assertEqual(result["content"]["commit"], checkpoint.CONTENT_COMMIT)
        self.assertEqual(result["content"]["parent"], checkpoint.BASE_COMMIT)
        self.assertEqual(
            [(item["path"], item["change"]) for item in result["changed_paths"]],
            [
                (path, checkpoint.EXPECTED_CHANGE_KIND[path])
                for path in checkpoint.EXPECTED_CHANGED_PATHS
            ],
        )
        self.assertEqual(
            set(result["root_change"]),
            {
                "path",
                "label",
                "official_tag",
                "base_file",
                "content_file",
                "preimage_block",
                "postimage_block",
                "proof",
                "statement",
                "outside_block_unchanged",
            },
        )
        self.assertEqual(result["root_change"]["preimage_block"]["bytes"], 230)
        self.assertEqual(result["root_change"]["postimage_block"]["bytes"], 1195)
        self.assertEqual(result["root_change"]["proof"]["bytes"], 1000)
        self.assertTrue(result["root_change"]["statement"]["unchanged"])
        self.assertTrue(result["root_change"]["outside_block_unchanged"])
        self.assertEqual(result["source_unit"]["next_source_unit"], "EGA I 6.6.5")
        self.assertEqual(
            result["post_content_metadata_contract"],
            {
                "allowed_changes": [{"path": checkpoint.OUTPUT_PATH, "change": "added"}],
                "source_drift": False,
            },
        )
        self.assertEqual(
            result["repository_state_contract"],
            {
                "content_commit": checkpoint.CONTENT_COMMIT,
                "content_tree": checkpoint.CONTENT_TREE,
                "required_head_relation": "content_commit_or_receipt_only_metadata_descendant",
                "allowed_changes": [{"path": checkpoint.OUTPUT_PATH, "change": "added"}],
                "validated": True,
            },
        )
        insertion = result["readme_change"]["ega_i_6_6_4_insertion"]
        self.assertEqual(insertion["preimage_occurrences"], 0)
        self.assertEqual(insertion["postimage_occurrences"], 1)
        self.assertTrue(insertion["exactly_once_between_stable_anchors"])
        self.assertTrue(
            result["readme_change"]["intended_ega_source_branch"][
                "outside_bytes_unchanged"
            ]
        )
        self.assertEqual(
            result["ledger_semantics"]["row_counts"]["ega/smap.csv"],
            {"base": 1249, "appended": 10, "content": 1259},
        )
        self.assertTrue(result["ledger_semantics"]["cross_references_exact"])
        self.assertTrue(
            result["authority_binding"]["authority_and_source_slice_exactly_cross_bound"]
        )
        for name in (
            "schema_status",
            "base_content_topology",
            "exact_changed_path_diff",
            "tooling_identities_bound",
        ):
            self.assertIn(name, result["checks"])

    def test_stale_omitted_proof_is_rejected(self) -> None:
        with self.assertRaisesRegex(checkpoint.CheckpointError, "postimage|stale"):
            checkpoint.validate_root_change(
                self.base_schemes,
                self.base_schemes,
                self.tags,
            )

    def test_extra_changed_path_is_rejected(self) -> None:
        changes = [
            (path, checkpoint.EXPECTED_CHANGE_KIND[path])
            for path in checkpoint.EXPECTED_CHANGED_PATHS
        ]
        changes.append(("morphisms.tex", "modified"))
        with self.assertRaisesRegex(checkpoint.CheckpointError, "ten-path"):
            checkpoint.validate_changed_path_contract(changes)

    def test_statement_change_is_rejected(self) -> None:
        changed = self.content_schemes.replace(
            b"Being quasi-compact is a property",
            b"Being universally closed is a property",
            1,
        )
        self.assertNotEqual(changed, self.content_schemes)
        with self.assertRaises(checkpoint.CheckpointError):
            checkpoint.validate_root_change(self.base_schemes, changed, self.tags)

    def test_official_tag_change_is_rejected(self) -> None:
        changed_tags = self.tags.replace(
            b"01K5,schemes-lemma-quasi-compact-preserved-base-change",
            b"ZZZZ,schemes-lemma-quasi-compact-preserved-base-change",
            1,
        )
        self.assertNotEqual(changed_tags, self.tags)
        with self.assertRaisesRegex(checkpoint.CheckpointError, "official tag"):
            checkpoint.validate_root_change(
                self.base_schemes,
                self.content_schemes,
                changed_tags,
            )

    def test_ledger_prefix_alteration_is_rejected(self) -> None:
        path = "ega/dec.csv"
        base = committed_blob(checkpoint.BASE_COMMIT, path)
        content = bytearray(committed_blob(checkpoint.CONTENT_COMMIT, path))
        content[0] = ord("X")
        with self.assertRaisesRegex(checkpoint.CheckpointError, "immutable prefix"):
            checkpoint.validate_ledger_append(path, base, bytes(content))

    def test_registry_mutation_is_rejected(self) -> None:
        with self.assertRaisesRegex(checkpoint.CheckpointError, "registry"):
            checkpoint.require_same_object("a" * 40, "b" * 40, "registry tree")

    def test_composition_mutation_is_rejected(self) -> None:
        with self.assertRaisesRegex(checkpoint.CheckpointError, "composition"):
            checkpoint.require_same_object(
                "a" * 40,
                "b" * 40,
                "composition-current.json",
            )

    def test_output_is_forced_to_canonical_repository_relative_path(self) -> None:
        self.assertEqual(
            checkpoint.canonical_output_path(ROOT, checkpoint.OUTPUT_PATH),
            ROOT / checkpoint.OUTPUT_PATH,
        )
        rejected = (
            str(ROOT / checkpoint.OUTPUT_PATH),
            "C:validation\\ega-i-6.6.4-source-checkpoint-2026-08-31.json",
            r"\\server\share\ega-i-6.6.4-source-checkpoint-2026-08-31.json",
            "validation/../validation/ega-i-6.6.4-source-checkpoint-2026-08-31.json",
            "validation/other.json",
        )
        for value in rejected:
            with self.subTest(value=value), self.assertRaises(checkpoint.CheckpointError):
                checkpoint.canonical_output_path(ROOT, value)

    def test_output_symlink_escape_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "repo"
            outside = Path(directory) / "outside"
            root.mkdir()
            outside.mkdir()
            try:
                (root / "validation").symlink_to(outside, target_is_directory=True)
            except OSError as error:
                validation = root / "validation"
                with mock.patch.object(
                    checkpoint,
                    "is_link_or_junction",
                    side_effect=lambda path: path == validation,
                ):
                    with self.assertRaisesRegex(
                        checkpoint.CheckpointError, "symlink|junction"
                    ):
                        checkpoint.canonical_output_path(root, checkpoint.OUTPUT_PATH)
                return
            with self.assertRaisesRegex(checkpoint.CheckpointError, "symlink|junction"):
                checkpoint.canonical_output_path(root, checkpoint.OUTPUT_PATH)

    def test_check_only_verifies_parsed_and_exact_bytes(self) -> None:
        expected = {"schema": "test", "status": "PASS"}
        expected_raw = checkpoint.serialize_checkpoint(expected)
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            target = root / "receipt.json"
            target.write_bytes(expected_raw)
            with mock.patch.object(checkpoint, "resolve_commit", return_value="a" * 40), \
                 mock.patch.object(checkpoint, "path_entry", return_value=None):
                identity = checkpoint.verify_existing_checkpoint(
                    root, target, expected, expected_raw
                )
                self.assertEqual(identity["bytes"], len(expected_raw))
                target.write_text(json.dumps(expected), encoding="utf-8")
                with self.assertRaisesRegex(checkpoint.CheckpointError, "byte-for-byte"):
                    checkpoint.verify_existing_checkpoint(root, target, expected, expected_raw)
                target.write_bytes(checkpoint.serialize_checkpoint({"schema": "stale"}))
                with self.assertRaisesRegex(checkpoint.CheckpointError, "parsed content"):
                    checkpoint.verify_existing_checkpoint(root, target, expected, expected_raw)

    def test_readme_duplicate_insertion_is_rejected(self) -> None:
        changed = self.content_readme + checkpoint.README_INSERTION_HEADING
        with self.assertRaises(checkpoint.CheckpointError):
            checkpoint.validate_readme_change(self.base_readme, changed)

    def test_exact_authority_contract_is_rejected_on_path_mutation(self) -> None:
        implementation = {
            "authority": copy.deepcopy(checkpoint.EXPECTED_AUTHORITY),
            "source_slice": copy.deepcopy(checkpoint.EXPECTED_SOURCE_SLICE),
        }
        implementation["authority"]["french_path"] = "source/ega1/wrong.tex"
        with self.assertRaisesRegex(checkpoint.CheckpointError, "authority"):
            checkpoint.validate_authority_binding(implementation)

    def test_post_content_change_kind_and_executables_are_rejected(self) -> None:
        checkpoint.validate_post_content_changes([(checkpoint.OUTPUT_PATH, "added")])
        for changes in (
            [(checkpoint.OUTPUT_PATH, "modified")],
            [(checkpoint.WRITER_PATH, "added")],
            [(checkpoint.OUTPUT_PATH, "added"), (checkpoint.TEST_PATH, "added")],
        ):
            with self.assertRaises(checkpoint.CheckpointError):
                checkpoint.validate_post_content_changes(changes)


if __name__ == "__main__":
    unittest.main()
