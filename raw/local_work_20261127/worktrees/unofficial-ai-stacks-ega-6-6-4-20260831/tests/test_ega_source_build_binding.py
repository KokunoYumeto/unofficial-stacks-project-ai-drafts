from __future__ import annotations

import copy
import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from tools import build_fixed_point as build
from tools import write_ega_source_checkpoint as producer


ROOT = Path(__file__).resolve().parents[1]


def run(repository: Path, *arguments: str, input_bytes: bytes | None = None) -> bytes:
    completed = subprocess.run(
        ["git", "-C", str(repository), *arguments],
        input=input_bytes,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if completed.returncode:
        raise AssertionError(completed.stderr.decode("utf-8", errors="replace"))
    return completed.stdout


def commit_paths(repository: Path, message: str, paths: list[str]) -> str:
    run(repository, "add", "--", *paths)
    run(repository, "commit", "-m", message, "--", *paths)
    return run(repository, "rev-parse", "HEAD").decode().strip()


class AuthoritativeCheckpointRepository:
    """Replay the reviewed content after the current hardened tools."""

    def __init__(self, root: Path) -> None:
        self.repository = root
        run(root.parent, "clone", "--shared", "--no-checkout", str(ROOT), str(root))
        run(root, "config", "user.name", "Checkpoint Binding Test")
        run(root, "config", "user.email", "checkpoint-binding@example.invalid")
        run(root, "config", "core.autocrlf", "false")
        run(root, "checkout", "--detach", producer.BASE_COMMIT)
        tool_paths = [path for path, _ in build.EGA_PRECONTENT_TOOL_ROLES]
        for relative in tool_paths:
            target = root / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / relative, target)
        self.base = commit_paths(root, "harden tools before EGA replay", tool_paths)
        self.base_tree = run(root, "rev-parse", "HEAD^{tree}").decode().strip()
        run(root, "cherry-pick", producer.CONTENT_COMMIT)
        self.content = run(root, "rev-parse", "HEAD").decode().strip()
        self.content_tree = run(root, "rev-parse", "HEAD^{tree}").decode().strip()
        with mock.patch.multiple(
            producer,
            BASE_COMMIT=self.base,
            BASE_TREE=self.base_tree,
            CONTENT_COMMIT=self.content,
            CONTENT_TREE=self.content_tree,
        ):
            self.checkpoint = producer.build_checkpoint(root, self.base, self.content)

    def reset_content(self) -> None:
        run(self.repository, "checkout", "-f", "--detach", self.content)

    def commit_checkpoint(self, mutate=None) -> str:
        self.reset_content()
        checkpoint = copy.deepcopy(self.checkpoint)
        if mutate is not None:
            mutate(checkpoint)
        producer.write_checkpoint(self.repository / producer.OUTPUT_PATH, checkpoint)
        return commit_paths(
            self.repository,
            "add exact EGA source checkpoint",
            [producer.OUTPUT_PATH],
        )


class EgaSourceBuildBindingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls._temporary = tempfile.TemporaryDirectory()
        cls.fixture = AuthoritativeCheckpointRepository(Path(cls._temporary.name) / "repo")

    @classmethod
    def tearDownClass(cls) -> None:
        cls._temporary.cleanup()

    def load(self, mutate=None):
        self.fixture.commit_checkpoint(mutate)
        return build.load_source_checkpoint(
            self.fixture.repository, Path(producer.OUTPUT_PATH)
        )

    def test_authoritative_producer_checkpoint_is_bound_exactly(self) -> None:
        binding, clean_paths, protected_inputs = self.load()
        self.assertEqual(binding["content"]["commit"], self.fixture.content)
        self.assertEqual(binding["protected_content_path_count"], 129)
        self.assertEqual(binding["protected_input_count"], len(protected_inputs))
        self.assertEqual(
            binding["protected_input_tuple_sha256"],
            build.changed_paths_tuple_sha256(list(protected_inputs)),
        )
        self.assertEqual(
            {item["role"] for item in binding["external_authority_inputs"]},
            {"canonical_french_authority", "english_discovery_reference"},
        )
        self.assertIn("schemes.tex", clean_paths)
        self.assertIn(producer.OUTPUT_PATH, clean_paths)
        build.require_source_checkpoint_unchanged(
            self.fixture.repository, binding, protected_inputs
        )

    def test_empty_security_placeholders_are_rejected_table(self) -> None:
        cases = (
            ("authority", {}, "authority"),
            ("ledger_appends", [], "ledger"),
            ("counts", {}, "counts"),
            ("claim", {}, "claim"),
        )
        for field, replacement, message in cases:
            with self.subTest(field=field):
                with self.assertRaisesRegex(RuntimeError, message):
                    self.load(lambda value, f=field, r=replacement: value.__setitem__(f, r))

    def test_post_content_contract_is_exact_table(self) -> None:
        cases = (
            lambda value: value["post_content_metadata_contract"].update(source_drift=True),
            lambda value: value["post_content_metadata_contract"]["allowed_changes"].append(
                {"path": "tools/build_fixed_point.py", "change": "modified"}
            ),
            lambda value: value["repository_state_contract"].update(validated=1),
            lambda value: value["repository_state_contract"]["allowed_changes"][0].update(
                change="modified"
            ),
        )
        for index, mutate in enumerate(cases):
            with self.subTest(case=index):
                with self.assertRaisesRegex(RuntimeError, "contract"):
                    self.load(mutate)

    def test_changed_path_type_and_order_are_rejected_table(self) -> None:
        def swap(value):
            value["changed_paths"][0], value["changed_paths"][1] = (
                value["changed_paths"][1], value["changed_paths"][0]
            )

        def boolean_bytes(value):
            value["changed_paths"][0]["content"]["bytes"] = True

        def duplicate(value):
            value["changed_paths"][1]["path"] = value["changed_paths"][0]["path"]

        for name, mutate in (("order", swap), ("type", boolean_bytes), ("duplicate", duplicate)):
            with self.subTest(case=name):
                with self.assertRaises(RuntimeError):
                    self.load(mutate)

    def test_protected_root_inventory_order_and_type_are_rejected_table(self) -> None:
        def swap(value):
            rows = value["unchanged_surfaces"]["other_root_tex"]["identities"]
            rows[0], rows[1] = rows[1], rows[0]

        def wrong_type(value):
            value["unchanged_surfaces"]["other_root_tex"]["root_tex_count"] = True

        for name, mutate in (("order", swap), ("type", wrong_type)):
            with self.subTest(case=name):
                with self.assertRaisesRegex(RuntimeError, "root-TeX"):
                    self.load(mutate)

    def test_receipt_roles_cannot_be_swapped(self) -> None:
        def mutate(value):
            value["inputs"]["implementation_receipt"], value["inputs"]["independent_review"] = (
                value["inputs"]["independent_review"],
                value["inputs"]["implementation_receipt"],
            )

        with self.assertRaisesRegex(RuntimeError, "roles|canonical paths"):
            self.load(mutate)

    def test_mid_build_protected_drift_is_rejected_table(self) -> None:
        paths = (
            "schemes.tex",
            "adequate.tex",
            "ega/dec.csv",
            build.EGA_IMPLEMENTATION_RECEIPT_PATH,
            "tags/tags",
            "ai-integrated/registry/overlays.json",
            "tools/build_fixed_point.py",
            producer.OUTPUT_PATH,
        )
        for relative in paths:
            with self.subTest(path=relative):
                binding, _, protected_inputs = self.load()
                path = self.fixture.repository / relative
                path.write_bytes(path.read_bytes() + b"\nDRIFT\n")
                with self.assertRaisesRegex(RuntimeError, "uncommitted changes|changed"):
                    build.require_source_checkpoint_unchanged(
                        self.fixture.repository, binding, protected_inputs
                    )

    def test_external_authority_file_is_checked_when_available(self) -> None:
        self.fixture.commit_checkpoint()
        relative = self.fixture.checkpoint["authority"]["french_path"]
        path = self.fixture.repository / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        try:
            path.write_bytes(b"not the canonical authority\n")
            with self.assertRaisesRegex(RuntimeError, "authority file differs"):
                build.load_source_checkpoint(
                    self.fixture.repository, Path(producer.OUTPUT_PATH)
                )
        finally:
            path.unlink(missing_ok=True)

    def test_changed_path_digest_is_row_order_and_bytes_sensitive(self) -> None:
        rows = [
            {"path": "a", "change": "added", "base": None, "content": {"bytes": 1}},
            {"path": "b", "change": "added", "base": None, "content": {"bytes": 2}},
        ]
        first = build.changed_paths_tuple_sha256(rows)
        self.assertNotEqual(first, build.changed_paths_tuple_sha256(list(reversed(rows))))
        rows[0]["content"]["bytes"] = 3
        self.assertNotEqual(first, build.changed_paths_tuple_sha256(rows))
        reordered_keys = [{key: row[key] for key in reversed(tuple(row))} for row in rows]
        self.assertEqual(
            build.changed_paths_tuple_sha256(rows),
            build.changed_paths_tuple_sha256(reordered_keys),
        )


if __name__ == "__main__":
    unittest.main()
