#!/usr/bin/env python3
"""Build a deterministic, path-sanitized errata preservation package.

The release directory follows the six-asset preservation layout: README.md,
RELEASE.json, SHA256SUMS.txt, and deterministic source, PDF, and validation
ZIP archives.  The source ZIP is a commit-bound projection of ``git archive``:
the live local account token is replaced in textual members, every replacement
is bound by an embedded manifest, and every other source member remains
byte-identical.  The other ZIPs use fixed metadata, ordering, and compression
settings.  Every archive is reopened and its member identities are checked
before any output is staged.

Only basenames, repository-relative archive member names, public identifiers,
byte counts, and cryptographic hashes enter generated public metadata.  Local
input and output paths are deliberately never serialized.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import hashlib
import io
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import stat
import subprocess
import sys
import tempfile
from typing import Any, Iterable, Mapping, Sequence
import zipfile


PROJECT_SLUG = "unofficial-stacks-project-ai-drafts"
PROJECT_TITLE = "Unofficial Stacks Project AI Drafts"
PROJECT_URL = (
    "https://github.com/KokunoYumeto/"
    "unofficial-stacks-project-ai-drafts"
)
ZENODO_CONCEPT_DOI = "10.5281/zenodo.22135180"
LICENSE_ID = "gfdl-1.2-only"
ZIP_TIMESTAMP = (1980, 1, 1, 0, 0, 0)
ZIP_COMPRESSION_LEVEL = 9
HASH_CHUNK_SIZE = 1024 * 1024
SOURCE_REDACTION_MANIFEST = "SOURCE_PRIVACY_REDACTION_MANIFEST.json"
ACCOUNT_REDACTION_REPLACEMENT = b"[LOCAL_ACCOUNT_REDACTED]"
ERRATA_PROFILE = "errata"
EGA_SEMANTIC_PROFILE = "ega-semantic"
EGA_SOURCE_PROFILE = "ega-source"
EGA_SEMANTIC_RECEIPT_SCHEMA = (
    "unofficial-ai-integrated-stacks-ega-semantic-checkpoint/v1"
)
EGA_SOURCE_RECEIPT_SCHEMA = (
    "unofficial-stacks-project-ai-drafts-ega-source-checkpoint/v1"
)
EGA_SCOPE_RE = re.compile(
    r"EGA (?P<volume>0|I|II|III|IV) §(?P<section>\d+(?:\.\d+)*)\Z"
)
EGA_SOURCE_UNIT_RE = re.compile(
    r"EGA (?P<volume>0|I|II|III|IV) (?P<section>\d+(?:\.\d+)*)\Z"
)
EGA_VOLUME_ORDER = {"0": 0, "I": 1, "II": 2, "III": 3, "IV": 4}
BUILD_SHARED_SUFFIXES = frozenset({".bst", ".cfg", ".cls", ".def", ".sty"})

# A preservation package may be cut from a commit later than the commit used
# for the fixed-point build, because validation and release receipts follow the
# build. Such descendants are safe only when the intervening changes cannot
# alter a TeX build. Keep this list deliberately narrow and fail closed for
# every other path.
NON_BUILD_RELEVANT_POST_BUILD_PATHS = frozenset(
    {
        "README.md",
        "STATUS.md",
        "VALIDATION.md",
        "ROADMAP.md",
        "PROVENANCE.md",
        "ai-integrated/README.md",
        "validation/README.md",
        ".github/workflows/validate.yml",
        "tools/build_errata_preservation_package.py",
        "tools/validate_unified_repository.py",
        "tools/instrument_r38_synctex.py",
        "tools/map_r38_visual_qa.py",
        "tools/write_r38_visual_qa_receipt.py",
        "tools/write_r38_release_receipt.py",
        "tests/test_changes_from_upstream.py",
        "ai-integrated/registry/admission-receipts/r38-clarification-0001.json",
    }
)
NON_BUILD_RELEVANT_POST_BUILD_PREFIXES = ("validation/",)

# The semantic-checkpoint profile can preserve semantic-index and publication
# metadata without turning that narrow exception into a general post-build
# source allowlist. Every changed path must also be named, hash-bound, and
# blob-bound by the checkpoint receipt.
EGA_SEMANTIC_PATHS = frozenset(
    {
        "ega/README.md",
        "ega/agent.csv",
        "ega/check.py",
        "ega/dec.csv",
        "ega/issues.csv",
        "ega/log.md",
        "ega/map.py",
        "ega/resid.csv",
        "ega/scope.json",
        "ega/smap.csv",
        "ega/vqa.csv",
    }
)
EGA_SEMANTIC_PUBLICATION_METADATA_PATHS = frozenset(
    {
        "README.md",
        "STATUS.md",
        "VALIDATION.md",
        "ROADMAP.md",
        "PROVENANCE.md",
        "validation/README.md",
        "tools/build_errata_preservation_package.py",
        "tools/publish_ega_semantic_zenodo.py",
    }
)

# Source-changing EGA checkpoints are intentionally narrower than semantic
# checkpoints.  The current profile admits one exact proof replacement in
# schemes.tex, its EGA dossier updates, and the receipts that prove the change.
# Expanding this set for a later source unit must be a reviewed code change, not
# data smuggled through a checkpoint receipt.
EGA_SOURCE_ROOT_PATH = "schemes.tex"
EGA_SOURCE_CHECKPOINT_PATH = (
    "validation/ega-i-6.6.4-source-checkpoint-2026-08-31.json"
)
EGA_SOURCE_DOSSIER_PATHS = frozenset(
    {
        "ega/README.md",
        "ega/agent.csv",
        "ega/check.py",
        "ega/dec.csv",
        "ega/resid.csv",
        "ega/scope.json",
        "ega/smap.csv",
    }
)
EGA_SOURCE_INPUT_RECEIPT_ROLES = frozenset(
    {"implementation_receipt", "independent_review"}
)
EGA_SOURCE_INPUT_RECEIPT_PATHS = {
    "implementation_receipt": (
        "validation/ega-i-6.6.4-semantic-checkpoint-2026-08-31.json"
    ),
    "independent_review": (
        "validation/ega-i-6.6.4-independent-review-2026-08-31.json"
    ),
}
EGA_SOURCE_INPUT_RECEIPT_SCHEMAS = {
    "implementation_receipt": (
        "unofficial-ai-integrated-stacks-ega-semantic-implementation/v1",
        "PASS_LOCAL_IMPLEMENTATION_ONLY",
    ),
    "independent_review": (
        "unofficial-stacks-project-ai-drafts-ega-independent-review/v1",
        "PASS_LOCAL_REVIEW_ONLY",
    ),
}
EGA_SOURCE_IMPLEMENTATION_SURFACES = (
    EGA_SOURCE_ROOT_PATH,
    "ega/README.md",
    "ega/agent.csv",
    "ega/check.py",
    "ega/dec.csv",
    "ega/resid.csv",
    "ega/scope.json",
    "ega/smap.csv",
)
EGA_SOURCE_EXPECTED_WRITE_BOUNDARY = (
    *EGA_SOURCE_IMPLEMENTATION_SURFACES,
    EGA_SOURCE_INPUT_RECEIPT_PATHS["implementation_receipt"],
)
EGA_SOURCE_POST_CONTENT_TOOLING_PATHS = frozenset(
    {
        "tools/write_ega_source_checkpoint.py",
        "tests/test_ega_source_checkpoint.py",
        "tools/build_fixed_point.py",
        "tests/test_ega_source_build_binding.py",
        "tools/build_errata_preservation_package.py",
        "tests/test_ega_source_package.py",
    }
)
EGA_SOURCE_LEDGER_CONTRACTS = {
    "ega/dec.csv": {
        "fieldnames": (
            "decision_id", "subject_id", "action", "state", "evidence",
            "supersedes", "rationale",
        ),
        "id_field": "decision_id",
        "prefix_rows": 328,
        "new_ids": ("D000329",),
    },
    "ega/smap.csv": {
        "fieldnames": (
            "edge_id", "source_unit", "source_part", "authority_state",
            "source_receipt", "source_receipt_sha256", "stacks_commit",
            "stacks_file", "stacks_label", "official_tag", "relation",
            "review_state", "coverage_claim", "evidence", "decision_id",
            "notes", "supersedes",
        ),
        "id_field": "edge_id",
        "prefix_rows": 1249,
        "new_ids": tuple(f"S{number:06d}" for number in range(1250, 1260)),
    },
    "ega/resid.csv": {
        "fieldnames": (
            "residual_id", "source_unit", "kind", "status", "evidence",
            "disposition", "decision_id", "supersedes",
        ),
        "id_field": "residual_id",
        "prefix_rows": 825,
        "new_ids": tuple(f"R{number:06d}" for number in range(826, 830)),
    },
    "ega/agent.csv": {
        "fieldnames": (
            "run_id", "task_id", "model", "thinking", "scope", "status",
            "duration_ms", "returned", "owner_check", "disposition", "writes",
        ),
        "id_field": "run_id",
        "prefix_rows": 256,
        "new_ids": ("A000257",),
    },
}
EGA_SOURCE_POST_BUILD_METADATA_PATHS = frozenset(
    {
        "README.md",
        "STATUS.md",
        "VALIDATION.md",
        "ROADMAP.md",
        "PROVENANCE.md",
        "validation/README.md",
    }
)
EGA_SOURCE_UNIT = {
    "name": "EGA I 6.6.4",
    "next_source_unit": "EGA I 6.6.5",
    "label": "lemma-quasi-compact-preserved-base-change",
    "official_tag": "01K5",
    "dependencies": ["01K4", "01JS"],
}
EGA_SOURCE_AUTHORITY = {
    "official_stacks_commit": "a04446e57ec1fbc252a871afcec7752fb2807b14",
    "french_commit": "6b38875842e3723b619d4aeeda9ed260a4f94f7c",
    "french_path": "source/ega1/ega1-6-fr.tex",
    "french_full_sha256": (
        "F95D2C43C1074A1CC6485D74E24F02BF8C5F098ADB571AA024B4B499F5CDE3FE"
    ),
    "french_slice_sha256": (
        "95A70DD85C4C0D7EE4C64052082F2DF176C163014762D721144CECEB458316BB"
    ),
    "english_role": "discovery_only_not_canonical_authority",
    "english_commit": "94d5c73ac9263b26043ad0551646b824b1030c9b",
    "english_path": "source/ega1/ega1-6.tex",
    "english_full_sha256": (
        "990DF9E209D804AAC103CE3B23C5F5F2307CD57B87C3A6F4F6E699AA9227C9FD"
    ),
    "english_slice_sha256": (
        "F36B6FCC7D2B40F6F174C1A3750B7E9EF13C0B556F0DD31A7BCE2AB24EA0784A"
    ),
}
EGA_SOURCE_COUNTS = {
    "active_statement_edges": 1252,
    "physical_statement_edges": 1259,
    "mapped_source_units": 418,
    "existing_official_tag_edges": 1239,
    "distinct_existing_official_tags": 350,
    "local_untagged_edges": 13,
    "full_statement_equivalences": 61,
    "active_residuals": 804,
    "physical_residuals": 829,
    "open_gaps": 12,
    "local_mirror_residuals": 13,
    "decisions": 329,
    "agent_rows": 257,
    "issues": 102,
    "registered_discovery_units": 9585,
    "quarantined_rows": 0,
}

SAFE_LABEL_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,127}\Z")
HEX_SHA_RE = re.compile(r"[0-9A-Fa-f]{7,64}\Z")
FULL_SHA_RE = re.compile(r"[0-9A-Fa-f]{40}|[0-9A-Fa-f]{64}\Z")
WINDOWS_ABSOLUTE_PATH_RE = re.compile(
    rb"(?i)(?<![A-Za-z0-9])(?:[A-Z]:[\\/]|\\\\[A-Za-z0-9._-]+[\\/])"
)
PRIVATE_POSIX_PATH_RE = re.compile(
    rb"(?i)(?<![A-Za-z0-9])/(?:Users|home|root|tmp|private|mnt|Volumes)"
    rb"(?:/|\Z)"
)
TEXT_SUFFIXES = frozenset(
    {
        "",
        ".aux",
        ".bib",
        ".blg",
        ".cfg",
        ".cls",
        ".csv",
        ".json",
        ".jsonl",
        ".log",
        ".md",
        ".out",
        ".py",
        ".rst",
        ".tex",
        ".toml",
        ".tsv",
        ".txt",
        ".yaml",
        ".yml",
    }
)


class PackageError(RuntimeError):
    """A deterministic validation or safe-output boundary failed."""


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    try:
        with path.open("rb") as handle:
            for chunk in iter(lambda: handle.read(HASH_CHUNK_SIZE), b""):
                digest.update(chunk)
    except OSError as exc:
        raise PackageError(f"cannot read input file {path.name!r}") from exc
    return digest.hexdigest().upper()


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest().upper()


def file_identity(path: Path, *, name: str | None = None) -> dict[str, Any]:
    try:
        size = path.stat().st_size
    except OSError as exc:
        raise PackageError(f"cannot inspect file {path.name!r}") from exc
    return {
        "name": name if name is not None else path.name,
        "bytes": size,
        "sha256": sha256_file(path),
    }


def json_bytes(value: Any) -> bytes:
    return (
        json.dumps(value, ensure_ascii=False, indent=2, sort_keys=False) + "\n"
    ).encode("utf-8")


def canonical_member_digest(members: Sequence[Mapping[str, Any]]) -> str:
    lines = [
        f"{item['sha256']}|{item['bytes']}|{item['name']}"
        for item in sorted(members, key=lambda value: str(value["name"]))
    ]
    return sha256_bytes((("\n".join(lines)) + "\n").encode("utf-8"))


def local_account_token() -> bytes | None:
    """Return the home-directory leaf for leak detection, never serialization."""

    try:
        token = Path.home().name.strip()
    except (OSError, RuntimeError):
        return None
    if len(token) < 3 or token.casefold() in {
        "admin",
        "administrator",
        "home",
        "root",
        "runner",
        "user",
        "users",
    }:
        return None
    return token.encode("utf-8", errors="ignore").lower() or None


def redact_account_token(data: bytes, account_token: bytes) -> tuple[bytes, int]:
    """Replace every case-insensitive account-token occurrence deterministically."""

    if not account_token:
        raise PackageError("local account token is unavailable")
    lowered = data.lower()
    cursor = 0
    pieces: list[bytes] = []
    replacements = 0
    while True:
        index = lowered.find(account_token, cursor)
        if index < 0:
            pieces.append(data[cursor:])
            break
        pieces.append(data[cursor:index])
        pieces.append(ACCOUNT_REDACTION_REPLACEMENT)
        cursor = index + len(account_token)
        replacements += 1
    return b"".join(pieces), replacements


def account_token_variants(account_token: bytes | None) -> tuple[bytes, ...]:
    if not account_token:
        return ()
    variants = [account_token]
    try:
        decoded = account_token.decode("utf-8")
    except UnicodeDecodeError:
        return tuple(variants)
    for encoding in ("utf-16-le", "utf-16-be"):
        candidate = decoded.encode(encoding)
        if candidate not in variants:
            variants.append(candidate)
    return tuple(variants)


def account_token_occurs(data: bytes, account_token: bytes | None) -> bool:
    lowered = data.lower()
    return any(variant in lowered for variant in account_token_variants(account_token))


def git_tree_modes(repository: Path, commit: str) -> dict[str, str]:
    try:
        completed = subprocess.run(
            [
                "git",
                "-C",
                os.fspath(repository),
                "ls-tree",
                "-r",
                "-z",
                commit,
            ],
            check=False,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
    except OSError as exc:
        raise PackageError("git is unavailable") from exc
    if completed.returncode:
        raise PackageError("could not enumerate the bound Git tree")
    modes: dict[str, str] = {}
    for record in (item for item in completed.stdout.split(b"\x00") if item):
        try:
            metadata, encoded_path = record.split(b"\t", 1)
            mode, object_type, _object_id = metadata.decode("ascii").split(" ", 2)
            resolved_path = encoded_path.decode("utf-8")
        except (UnicodeDecodeError, ValueError) as exc:
            raise PackageError("Git tree entry metadata is malformed") from exc
        if object_type != "blob" or mode not in {"100644", "100755", "120000"}:
            raise PackageError("Git tree contains an unsupported source entry")
        if resolved_path in modes:
            raise PackageError("Git tree contains a duplicate source path")
        modes[resolved_path] = mode
    if not modes:
        raise PackageError("bound Git tree is empty")
    return modes


def validate_redactable_source_text(
    info: zipfile.ZipInfo,
    data: bytes,
    *,
    git_mode: str,
) -> None:
    mode = (info.external_attr >> 16) & 0xFFFF
    if git_mode not in {"100644", "100755"} or (
        mode and not stat.S_ISREG(mode)
    ):
        raise PackageError(
            f"non-regular source member {info.filename!r} contains the local "
            "account token"
        )
    if b"\x00" in data:
        raise PackageError(
            f"binary source member {info.filename!r} contains the local account token"
        )
    try:
        data.decode("utf-8", errors="strict")
    except UnicodeDecodeError as exc:
        raise PackageError(
            f"non-UTF-8 source member {info.filename!r} contains the local "
            "account token"
        ) from exc


def strip_zip64_extra(extra: bytes) -> bytes:
    """Remove only ZIP64 size metadata after a member payload length changes."""

    cursor = 0
    pieces: list[bytes] = []
    while cursor < len(extra):
        if cursor + 4 > len(extra):
            raise PackageError("source ZIP contains malformed extra-field metadata")
        field_id = int.from_bytes(extra[cursor : cursor + 2], "little")
        field_size = int.from_bytes(extra[cursor + 2 : cursor + 4], "little")
        end = cursor + 4 + field_size
        if end > len(extra):
            raise PackageError("source ZIP contains malformed extra-field metadata")
        if field_id != 0x0001:
            pieces.append(extra[cursor:end])
        cursor = end
    return b"".join(pieces)


def assert_no_local_path_bytes(
    data: bytes,
    *,
    public_name: str,
    account_token: bytes | None,
) -> None:
    if WINDOWS_ABSOLUTE_PATH_RE.search(data) or PRIVATE_POSIX_PATH_RE.search(data):
        raise PackageError(
            f"public text {public_name!r} contains a local absolute path"
        )
    if account_token_occurs(data, account_token):
        raise PackageError(
            f"public text {public_name!r} contains a local account name"
        )


def assert_no_local_account_bytes(
    data: bytes,
    *,
    public_name: str,
    account_token: bytes | None,
) -> None:
    """Reject the live account name while allowing already-redacted provenance."""

    if account_token_occurs(data, account_token):
        raise PackageError(
            f"public text {public_name!r} contains a local account name"
        )


def is_public_text_member(name: str) -> bool:
    normalized = name[:-1] if name.endswith("/") else name
    return PurePosixPath(normalized).suffix.lower() in TEXT_SUFFIXES


def safe_member_name(name: str, *, directory_allowed: bool) -> None:
    if not name or "\\" in name or "\x00" in name:
        raise PackageError("archive contains an invalid member name")
    if any(ord(character) < 32 for character in name):
        raise PackageError("archive contains a control character in a member name")
    is_directory = name.endswith("/")
    normalized = name[:-1] if is_directory else name
    if is_directory and not directory_allowed:
        raise PackageError("archive contains an unexpected directory member")
    if not normalized:
        raise PackageError("archive contains an empty member name")
    path = PurePosixPath(normalized)
    if path.is_absolute() or any(part in {"", ".", ".."} for part in path.parts):
        raise PackageError("archive contains an unsafe member name")
    if ":" in path.parts[0]:
        raise PackageError("archive contains a drive-qualified member name")


def repository_receipt_input(
    repository: Path,
    requested: Path,
    *,
    role: str,
) -> tuple[Path, str]:
    """Resolve one archive input without permitting traversal or symlink escape."""

    if requested.is_absolute() or requested.drive:
        raise PackageError(f"{role} path must be repository-relative")
    raw_parts = re.split(r"[\\/]", os.fspath(requested))
    if ".." in raw_parts:
        raise PackageError(f"{role} path contains parent traversal")
    try:
        repository_root = repository.resolve(strict=True)
        resolved = (repository_root / requested).resolve(strict=True)
    except OSError as exc:
        raise PackageError(f"{role} path cannot be resolved") from exc
    try:
        logical = resolved.relative_to(repository_root).as_posix()
    except ValueError as exc:
        raise PackageError(f"{role} path escapes the repository") from exc
    safe_member_name(logical, directory_allowed=False)
    if not resolved.is_file():
        raise PackageError(f"{role} is not a regular file")
    return resolved, logical


def git_output(repository: Path, *arguments: str) -> str:
    command = ["git", "-C", os.fspath(repository), *arguments]
    try:
        completed = subprocess.run(
            command,
            check=False,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
    except OSError as exc:
        raise PackageError("git is unavailable") from exc
    if completed.returncode:
        raise PackageError(f"git {arguments[0]} failed")
    return completed.stdout.strip()


def git_bytes(repository: Path, *arguments: str) -> bytes:
    command = ["git", "-C", os.fspath(repository), *arguments]
    try:
        completed = subprocess.run(
            command,
            check=False,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
    except OSError as exc:
        raise PackageError("git is unavailable") from exc
    if completed.returncode:
        raise PackageError(f"git {arguments[0]} failed")
    return completed.stdout


def resolve_commit(repository: Path, requested: str) -> tuple[str, str, str]:
    if not HEX_SHA_RE.fullmatch(requested):
        raise PackageError("source commit must be a hexadecimal Git object ID")
    commit = git_output(repository, "rev-parse", "--verify", f"{requested}^{{commit}}")
    if not FULL_SHA_RE.fullmatch(commit):
        raise PackageError("git returned an invalid source commit identity")
    if not commit.lower().startswith(requested.lower()):
        raise PackageError("resolved source commit does not match the requested ID")
    tree = git_output(repository, "rev-parse", "--verify", f"{commit}^{{tree}}")
    if not FULL_SHA_RE.fullmatch(tree):
        raise PackageError("git returned an invalid source tree identity")
    epoch_text = git_output(repository, "show", "-s", "--format=%ct", commit)
    try:
        epoch = int(epoch_text)
    except ValueError as exc:
        raise PackageError("git returned an invalid source commit time") from exc
    created_utc = (
        dt.datetime.fromtimestamp(epoch, tz=dt.timezone.utc)
        .replace(microsecond=0)
        .isoformat()
        .replace("+00:00", "Z")
    )
    return commit.lower(), tree.lower(), created_utc


def git_changed_paths(repository: Path, base: str, content: str) -> list[str]:
    raw = git_bytes(
        repository,
        "diff",
        "--name-only",
        "-z",
        "--no-renames",
        "--diff-filter=ACDMRTUXB",
        f"{base}..{content}",
        "--",
    )
    try:
        paths = [item.decode("utf-8") for item in raw.split(b"\x00") if item]
    except UnicodeDecodeError as exc:
        raise PackageError("Git changed-path inventory is not UTF-8") from exc
    if len(paths) != len(set(paths)):
        raise PackageError("Git changed-path inventory contains duplicates")
    return sorted(paths)


def git_blob_identity(repository: Path, commit: str, path: str) -> dict[str, Any]:
    object_id = git_output(repository, "rev-parse", "--verify", f"{commit}:{path}")
    if not FULL_SHA_RE.fullmatch(object_id):
        raise PackageError(f"Git returned an invalid blob identity for {path!r}")
    if git_output(repository, "cat-file", "-t", object_id) != "blob":
        raise PackageError(f"checkpoint path {path!r} is not a regular Git blob")
    data = git_bytes(repository, "cat-file", "blob", object_id)
    return {
        "path": path,
        "bytes": len(data),
        "sha256": sha256_bytes(data),
        "git_blob": object_id.lower(),
    }


def git_regular_blob_mode(repository: Path, commit: str, path: str) -> str:
    raw = git_output(repository, "ls-tree", commit, "--", path)
    try:
        metadata, observed_path = raw.split("\t", 1)
        mode, kind, _object_id = metadata.split()
    except ValueError as exc:
        raise PackageError(f"Git path has a malformed tree record: {path}") from exc
    if observed_path != path or mode != "100644" or kind != "blob":
        raise PackageError(f"Git path is not a regular 100644 blob: {path}")
    return mode


def validate_build_critical_blob_equivalence(
    repository: Path,
    *,
    build_commit: str,
    release_commit: str,
    build_receipt: Mapping[str, Any],
) -> dict[str, Any]:
    """Prove the exact bounded inputs used by the fixed-point builder agree.

    A validated build may have been recorded on a linked validation branch and
    later imported into the protected publication lineage. In that case commit
    ancestry alone is neither necessary nor sufficient evidence. The builder's
    own bounded clean-tree contract identifies the complete relevant input set;
    this function requires every one of those Git blobs to be identical.
    """

    builder = build_receipt.get("builder")
    composition = build_receipt.get("composition")
    build = build_receipt.get("build")
    if not isinstance(builder, Mapping) or not isinstance(composition, Mapping):
        raise PackageError("build receipt lacks builder or composition evidence")
    if not isinstance(build, Mapping):
        raise PackageError("build receipt lacks its bounded build profile")
    builder_path = builder.get("path")
    composition_path = composition.get("receipt")
    raw_stems = build.get("stems")
    if builder_path != "tools/build_fixed_point.py":
        raise PackageError("build receipt uses an unexpected fixed-point builder")
    if not isinstance(composition_path, str) or not composition_path:
        raise PackageError("build receipt lacks its composition receipt path")
    if (
        not isinstance(raw_stems, list)
        or not raw_stems
        or any(
            not isinstance(stem, str)
            or not re.fullmatch(r"[a-z0-9][a-z0-9-]*", stem)
            for stem in raw_stems
        )
        or len(raw_stems) != len(set(raw_stems))
    ):
        raise PackageError("build receipt has an invalid stem inventory")

    critical_paths = {
        builder_path,
        composition_path,
        "preamble.tex",
        "chapters.tex",
        "my.bib",
        *(f"{stem}.tex" for stem in raw_stems),
    }
    for commit in (build_commit, release_commit):
        raw_names = git_bytes(
            repository, "ls-tree", "-z", "--name-only", commit
        )
        try:
            root_names = [
                item.decode("utf-8")
                for item in raw_names.split(b"\x00")
                if item
            ]
        except UnicodeDecodeError as exc:
            raise PackageError("Git root-file inventory is not UTF-8") from exc
        critical_paths.update(
            name
            for name in root_names
            if PurePosixPath(name).suffix.casefold() in BUILD_SHARED_SUFFIXES
        )

    identities: list[dict[str, str]] = []
    for path in sorted(critical_paths):
        safe_member_name(path, directory_allowed=False)
        try:
            build_blob = git_output(
                repository, "rev-parse", "--verify", f"{build_commit}:{path}"
            ).lower()
            release_blob = git_output(
                repository, "rev-parse", "--verify", f"{release_commit}:{path}"
            ).lower()
        except PackageError as exc:
            raise PackageError(
                f"build-critical path is absent from one source tree: {path}"
            ) from exc
        if (
            git_output(repository, "cat-file", "-t", build_blob) != "blob"
            or git_output(repository, "cat-file", "-t", release_blob) != "blob"
        ):
            raise PackageError(f"build-critical path is not a Git blob: {path}")
        if build_blob != release_blob:
            raise PackageError(
                f"build-critical Git blob changed after the bound fixed-point build: {path}"
            )
        identities.append({"path": path, "git_blob": build_blob})

    return {
        "status": "PASS",
        "path_count": len(identities),
        "paths": identities,
        "tuple_sha256": sha256_bytes(json_bytes(identities)),
        "different_paths": [],
    }


def validate_ega_semantic_path(path: str) -> None:
    safe_member_name(path, directory_allowed=False)
    if ":" in path:
        raise PackageError("checkpoint receipt contains a colon-qualified path")
    pure = PurePosixPath(path)
    lowered_parts = tuple(part.casefold() for part in pure.parts)
    if len(pure.parts) == 1 and pure.suffix.casefold() in {".tex", ".pdf"}:
        raise PackageError(
            "EGA semantic checkpoint changes a root-level TeX or PDF path"
        )
    if (
        "registry" in lowered_parts
        or re.search(
            r"(?:^|[/_.-])(?:lease|leases|composition)(?=$|[/_.-])",
            path.casefold(),
        )
    ):
        raise PackageError(
            "EGA semantic checkpoint changes registry, lease, or composition state"
        )
    allowed = (
        path in EGA_SEMANTIC_PATHS
        or path in EGA_SEMANTIC_PUBLICATION_METADATA_PATHS
        or path == "validation/.gitattributes"
        or re.fullmatch(r"ega/qa/[aef]/v\d{6}\.png", path) is not None
        or (
            path.startswith("validation/")
            and len(pure.parts) == 2
            and pure.suffix.casefold() in {".json", ".md", ".txt"}
        )
    )
    if not allowed:
        raise PackageError(
            f"EGA semantic checkpoint declares a path outside its profile: {path}"
        )


def validate_ega_source_path(path: str) -> None:
    """Fence a source checkpoint to its one proof and bound EGA evidence."""

    safe_member_name(path, directory_allowed=False)
    if ":" in path:
        raise PackageError("EGA source checkpoint contains a colon-qualified path")
    pure = PurePosixPath(path)
    lowered = path.casefold()
    lowered_parts = tuple(part.casefold() for part in pure.parts)
    if (
        "registry" in lowered_parts
        or "tags" in lowered_parts
        or re.search(
            r"(?:^|[/_.-])(?:lease|leases|composition)(?=$|[/_.-])",
            lowered,
        )
    ):
        raise PackageError(
            "EGA source checkpoint changes registry, tags, lease, or composition state"
        )
    if len(pure.parts) == 1 and pure.suffix.casefold() == ".pdf":
        raise PackageError("EGA source checkpoint changes a root-level PDF")
    if len(pure.parts) == 1 and pure.suffix.casefold() == ".tex":
        if path != EGA_SOURCE_ROOT_PATH:
            raise PackageError(
                f"EGA source checkpoint changes undeclared root TeX path: {path}"
            )
        return
    if path in EGA_SOURCE_DOSSIER_PATHS or path in set(
        EGA_SOURCE_INPUT_RECEIPT_PATHS.values()
    ):
        return
    raise PackageError(
        f"EGA source checkpoint declares a path outside its profile: {path}"
    )


def declared_blob_identity(
    repository: Path,
    *,
    commit: str,
    path: str,
    value: Any,
    role: str,
    include_path: bool = False,
) -> dict[str, Any]:
    expected_keys = {"bytes", "sha256", "git_blob"}
    if include_path:
        expected_keys.add("path")
    if not isinstance(value, Mapping) or set(value) != expected_keys:
        raise PackageError(
            f"{role} must contain exactly " + "/".join(sorted(expected_keys))
        )
    if include_path and value.get("path") != path:
        raise PackageError(f"{role} has an unexpected path")
    git_regular_blob_mode(repository, commit, path)
    expected_bytes = value.get("bytes")
    expected_sha = value.get("sha256")
    expected_blob = value.get("git_blob")
    if not isinstance(expected_bytes, int) or expected_bytes < 0:
        raise PackageError(f"{role} has an invalid byte count")
    if not isinstance(expected_sha, str) or re.fullmatch(
        r"[0-9A-Fa-f]{64}", expected_sha
    ) is None:
        raise PackageError(f"{role} has an invalid SHA-256")
    if not isinstance(expected_blob, str) or FULL_SHA_RE.fullmatch(
        expected_blob
    ) is None:
        raise PackageError(f"{role} has an invalid Git blob")
    observed = git_blob_identity(repository, commit, path)
    if (
        observed["bytes"] != expected_bytes
        or observed["sha256"] != expected_sha.upper()
        or observed["git_blob"] != expected_blob.lower()
    ):
        raise PackageError(f"{role} does not match its Git blob")
    return observed


def single_replacement_span(before: bytes, after: bytes) -> tuple[bytes, bytes, int]:
    """Return the only possible contiguous replacement after stripping equality."""

    prefix = 0
    limit = min(len(before), len(after))
    while prefix < limit and before[prefix] == after[prefix]:
        prefix += 1
    suffix = 0
    before_remaining = len(before) - prefix
    after_remaining = len(after) - prefix
    while (
        suffix < before_remaining
        and suffix < after_remaining
        and before[len(before) - 1 - suffix] == after[len(after) - 1 - suffix]
    ):
        suffix += 1
    before_end = len(before) - suffix if suffix else len(before)
    after_end = len(after) - suffix if suffix else len(after)
    return before[prefix:before_end], after[prefix:after_end], prefix


def ega_source_unit_order(value: str) -> tuple[int, tuple[int, ...]]:
    match = EGA_SOURCE_UNIT_RE.fullmatch(value)
    if match is None:
        raise PackageError(f"invalid EGA source unit: {value}")
    return (
        EGA_VOLUME_ORDER[match.group("volume")],
        tuple(int(part) for part in match.group("section").split(".")),
    )


def git_root_tex_blobs(repository: Path, commit: str) -> dict[str, str]:
    raw = git_bytes(repository, "ls-tree", "-z", commit)
    result: dict[str, str] = {}
    for record in raw.split(b"\x00"):
        if not record:
            continue
        try:
            metadata, raw_path = record.split(b"\t", 1)
            mode, kind, object_id = metadata.decode("ascii").split()
            path = raw_path.decode("utf-8")
        except (ValueError, UnicodeDecodeError) as exc:
            raise PackageError("Git returned a malformed root-tree record") from exc
        if "/" not in path and PurePosixPath(path).suffix.casefold() == ".tex":
            if mode != "100644" or kind != "blob" or not FULL_SHA_RE.fullmatch(
                object_id
            ):
                raise PackageError(f"root TeX path is not a regular blob: {path}")
            result[path] = object_id.lower()
    return result


def require_path_blob_equivalence(
    repository: Path,
    *,
    first_commit: str,
    second_commit: str,
    paths: Iterable[str],
    relation: str,
) -> list[dict[str, str]]:
    identities: list[dict[str, str]] = []
    for path in sorted(set(paths)):
        try:
            git_regular_blob_mode(repository, first_commit, path)
            git_regular_blob_mode(repository, second_commit, path)
            first = git_blob_identity(repository, first_commit, path)
            second = git_blob_identity(repository, second_commit, path)
        except PackageError as exc:
            raise PackageError(
                f"{relation} path is absent from one source tree: {path}"
            ) from exc
        if first["git_blob"] != second["git_blob"]:
            raise PackageError(f"{relation} changed a protected blob: {path}")
        identities.append({"path": path, "git_blob": first["git_blob"]})
    return identities


def parse_ega_csv_bytes(
    raw: bytes,
    *,
    path: str,
    expected_fieldnames: Sequence[str] | None = None,
) -> tuple[tuple[str, ...], list[dict[str, str]]]:
    """Strictly parse one LF-terminated UTF-8 EGA CSV blob."""

    if not raw.endswith(b"\n") or b"\r" in raw:
        raise PackageError(f"EGA ledger {path} must be LF-terminated without CR bytes")
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise PackageError(f"EGA ledger {path} is not UTF-8") from exc
    reader = csv.DictReader(io.StringIO(text, newline=""))
    if reader.fieldnames is None:
        raise PackageError(f"EGA ledger {path} lacks a CSV header")
    fieldnames = tuple(reader.fieldnames)
    if (
        not fieldnames
        or any(not isinstance(field, str) or not field for field in fieldnames)
        or len(fieldnames) != len(set(fieldnames))
    ):
        raise PackageError(f"EGA ledger {path} has an invalid CSV header")
    if expected_fieldnames is not None and fieldnames != tuple(expected_fieldnames):
        raise PackageError(f"EGA ledger {path} CSV schema changed")
    rows: list[dict[str, str]] = []
    for index, raw_row in enumerate(reader, start=1):
        if set(raw_row) != set(fieldnames) or any(
            not isinstance(raw_row.get(field), str) for field in fieldnames
        ):
            raise PackageError(f"EGA ledger {path} has a ragged CSV row {index}")
        rows.append({field: str(raw_row[field]) for field in fieldnames})
    return fieldnames, rows


def active_ega_rows(
    rows: Sequence[Mapping[str, str]],
    *,
    id_field: str,
    id_pattern: str,
) -> tuple[list[Mapping[str, str]], set[str]]:
    superseded: set[str] = set()
    for row in rows:
        superseded.update(re.findall(id_pattern, row.get("supersedes", "")))
    identifiers = [row.get(id_field, "") for row in rows]
    if (
        any(not identifier for identifier in identifiers)
        or len(identifiers) != len(set(identifiers))
        or not superseded.issubset(identifiers)
    ):
        raise PackageError(f"EGA ledger has invalid {id_field} supersession state")
    return [row for row in rows if row[id_field] not in superseded], superseded


def recompute_ega_source_counts(
    repository: Path,
    *,
    content_commit: str,
    ledger_rows: Mapping[str, Sequence[Mapping[str, str]]],
) -> dict[str, int]:
    smap = ledger_rows["ega/smap.csv"]
    resid = ledger_rows["ega/resid.csv"]
    dec = ledger_rows["ega/dec.csv"]
    agent = ledger_rows["ega/agent.csv"]
    _, issues = parse_ega_csv_bytes(
        git_bytes(repository, "show", f"{content_commit}:ega/issues.csv"),
        path="ega/issues.csv",
    )
    _, units = parse_ega_csv_bytes(
        git_bytes(repository, "show", f"{content_commit}:ega/units.csv"),
        path="ega/units.csv",
    )
    active_smap, superseded_smap = active_ega_rows(
        smap, id_field="edge_id", id_pattern=r"S\d{6}"
    )
    active_resid, superseded_resid = active_ega_rows(
        resid, id_field="residual_id", id_pattern=r"R\d{6}"
    )
    counts = {
        "active_statement_edges": len(active_smap),
        "physical_statement_edges": len(smap),
        "mapped_source_units": len({row.get("source_unit") for row in active_smap}),
        "existing_official_tag_edges": sum(
            bool(row.get("official_tag")) for row in active_smap
        ),
        "distinct_existing_official_tags": len(
            {row.get("official_tag") for row in active_smap if row.get("official_tag")}
        ),
        "local_untagged_edges": sum(
            not row.get("official_tag") for row in active_smap
        ),
        "full_statement_equivalences": sum(
            row.get("relation") == "equivalent"
            and row.get("coverage_claim") == "full_statement"
            for row in active_smap
        ),
        "active_residuals": len(active_resid),
        "physical_residuals": len(resid),
        "open_gaps": sum(row.get("status") == "open_gap" for row in active_resid),
        "local_mirror_residuals": sum(
            row.get("status") == "integrated_local_mirror"
            for row in active_resid
        ),
        "decisions": len(dec),
        "agent_rows": len(agent),
        "issues": len(issues),
        "registered_discovery_units": len(units),
        "quarantined_rows": sum(
            "quarantin" in row.get("review_state", "").lower() for row in smap
        )
        + sum("quarantin" in row.get("status", "").lower() for row in resid),
    }
    if len(superseded_smap) != 7 or len(superseded_resid) != 25:
        raise PackageError("EGA source ledger supersession counts changed")
    return counts


def validate_ega_ledger_cross_references(
    appended_rows: Mapping[str, Sequence[Mapping[str, str]]],
) -> None:
    decision_id = "D000329"
    source_key = "ega:I.6.6.4"
    decision_rows = appended_rows["ega/dec.csv"]
    smap_rows = appended_rows["ega/smap.csv"]
    resid_rows = appended_rows["ega/resid.csv"]
    agent_rows = appended_rows["ega/agent.csv"]
    if (
        len(decision_rows) != 1
        or decision_rows[0].get("decision_id") != decision_id
        or decision_rows[0].get("subject_id") != source_key
        or decision_rows[0].get("state") != "active"
    ):
        raise PackageError("EGA source decision append is not the 6.6.4 decision")
    for path, rows in (("ega/smap.csv", smap_rows), ("ega/resid.csv", resid_rows)):
        if any(
            row.get("decision_id") != decision_id
            or not str(row.get("source_unit", "")).startswith(source_key)
            for row in rows
        ):
            raise PackageError(f"EGA source {path} append has a broken decision cross-reference")
    tagged_root_rows = [
        row
        for row in smap_rows
        if row.get("official_tag") == EGA_SOURCE_UNIT["official_tag"]
        and row.get("stacks_label")
        == f"schemes-{EGA_SOURCE_UNIT['label']}"
    ]
    joined_smap_evidence = " ".join(
        " ".join(str(value) for value in row.values()) for row in smap_rows
    )
    if len(tagged_root_rows) != 1 or any(
        dependency not in joined_smap_evidence
        for dependency in EGA_SOURCE_UNIT["dependencies"]
    ):
        raise PackageError("EGA source statement append is not bound to 01K5 dependencies")
    if len(agent_rows) != 1:
        raise PackageError("EGA source agent append is not singular")
    agent = agent_rows[0]
    if (
        EGA_SOURCE_UNIT["name"] not in agent.get("scope", "")
        or agent.get("status") != "completed"
        or tuple(agent.get("writes", "").split("|"))
        != EGA_SOURCE_EXPECTED_WRITE_BOUNDARY
        or any(
            identifier not in agent.get("returned", "")
            for identifier in (decision_id, "S001250", "S001259", "R000826", "R000829")
        )
    ):
        raise PackageError("EGA source agent append does not cross-bind its exact outputs")


def ega_scope_order(value: str) -> tuple[int, tuple[int, ...]]:
    match = EGA_SCOPE_RE.fullmatch(value)
    if match is None:
        raise PackageError(f"invalid EGA scope: {value}")
    return (
        EGA_VOLUME_ORDER[match.group("volume")],
        tuple(int(part) for part in match.group("section").split(".")),
    )


def validate_ega_semantic_checkpoint_receipt(
    repository: Path,
    receipt: Mapping[str, Any],
    *,
    release_commit: str,
) -> dict[str, Any]:
    if receipt.get("schema") != EGA_SEMANTIC_RECEIPT_SCHEMA:
        raise PackageError("checkpoint receipt has an unsupported schema")
    if receipt.get("status") != "PASS":
        raise PackageError("checkpoint receipt status is not PASS")
    scope = receipt.get("scope")
    if not isinstance(scope, Mapping):
        raise PackageError("checkpoint receipt lacks its EGA semantic scope")
    closed_scope = scope.get("closed")
    continuation = scope.get("continuation")
    if not isinstance(closed_scope, str) or EGA_SCOPE_RE.fullmatch(
        closed_scope
    ) is None:
        raise PackageError("checkpoint receipt has an invalid closed EGA scope")
    if not isinstance(continuation, str) or EGA_SCOPE_RE.fullmatch(
        continuation
    ) is None:
        raise PackageError("checkpoint receipt has an invalid EGA continuation")
    if ega_scope_order(continuation) <= ega_scope_order(closed_scope):
        raise PackageError("checkpoint continuation must advance beyond closed scope")
    if tuple(scope.get(field) for field in (
        "semantic_only", "new_errata_round", "root_tex_changed",
        "root_pdf_changed",
    )) != (True, False, False, False):
        raise PackageError("checkpoint semantic/root-source scope flags changed")

    requested_base = receipt.get("base_commit")
    requested_content = receipt.get("content_commit")
    if not isinstance(requested_base, str) or not FULL_SHA_RE.fullmatch(
        requested_base
    ):
        raise PackageError("checkpoint receipt has an invalid base_commit")
    if not isinstance(requested_content, str) or not FULL_SHA_RE.fullmatch(
        requested_content
    ):
        raise PackageError("checkpoint receipt has an invalid content_commit")
    base_commit, base_tree, _ = resolve_commit(repository, requested_base)
    content_commit, content_tree, _ = resolve_commit(repository, requested_content)
    declared_base_tree = receipt.get("base_tree")
    declared_content_tree = receipt.get("content_tree")
    if (
        not isinstance(declared_base_tree, str)
        or declared_base_tree.casefold() != base_tree.casefold()
    ):
        raise PackageError("checkpoint receipt base_tree does not match base_commit")
    if (
        not isinstance(declared_content_tree, str)
        or declared_content_tree.casefold() != content_tree.casefold()
    ):
        raise PackageError(
            "checkpoint receipt content_tree does not match content_commit"
        )
    merge_base = git_output(repository, "merge-base", base_commit, content_commit)
    if merge_base.lower() != base_commit:
        raise PackageError(
            "checkpoint receipt content_commit does not descend from base_commit"
        )
    release_after_content_paths: list[str] = []
    if content_commit != release_commit:
        content_release_base = git_output(
            repository, "merge-base", content_commit, release_commit
        )
        if content_release_base.lower() != content_commit.lower():
            raise PackageError(
                "packaged source commit does not descend from checkpoint content"
            )
        release_after_content_paths = git_changed_paths(
            repository, content_commit, release_commit
        )
        disallowed_release_paths = [
            path for path in release_after_content_paths
            if path not in EGA_SEMANTIC_PUBLICATION_METADATA_PATHS
            and not (
                path.startswith("validation/")
                and PurePosixPath(path).suffix.casefold()
                in {".json", ".md", ".txt"}
            )
        ]
        if disallowed_release_paths:
            raise PackageError(
                "post-content semantic release commit changes a non-metadata path: "
                + ", ".join(disallowed_release_paths[:5])
            )

    raw_items = receipt.get("changed_paths")
    if not isinstance(raw_items, list) or not raw_items:
        raise PackageError("checkpoint receipt changed_paths must be a nonempty list")
    declared: list[dict[str, Any]] = []
    seen: set[str] = set()
    for raw_item in raw_items:
        if not isinstance(raw_item, Mapping):
            raise PackageError("checkpoint receipt has a malformed changed-path item")
        if set(raw_item) != {"path", "bytes", "sha256", "git_blob"}:
            raise PackageError(
                "checkpoint changed-path items require only path/bytes/sha256/git_blob"
            )
        path = raw_item.get("path")
        expected_bytes = raw_item.get("bytes")
        expected_sha = raw_item.get("sha256")
        expected_blob = raw_item.get("git_blob")
        if not isinstance(path, str) or not path:
            raise PackageError("checkpoint receipt has an invalid changed path")
        validate_ega_semantic_path(path)
        if path in seen:
            raise PackageError("checkpoint receipt contains duplicate changed paths")
        seen.add(path)
        if not isinstance(expected_bytes, int) or expected_bytes < 0:
            raise PackageError(f"checkpoint path {path!r} has an invalid byte count")
        if not isinstance(expected_sha, str) or not re.fullmatch(
            r"[0-9A-Fa-f]{64}", expected_sha
        ):
            raise PackageError(f"checkpoint path {path!r} has an invalid SHA-256")
        if not isinstance(expected_blob, str) or not FULL_SHA_RE.fullmatch(
            expected_blob
        ):
            raise PackageError(f"checkpoint path {path!r} has an invalid Git blob")
        try:
            observed = git_blob_identity(repository, content_commit, path)
        except PackageError as exc:
            raise PackageError(
                f"checkpoint path {path!r} is absent from content_commit"
            ) from exc
        if (
            expected_bytes != observed["bytes"]
            or expected_sha.upper() != observed["sha256"]
            or expected_blob.lower() != observed["git_blob"]
        ):
            raise PackageError(
                f"checkpoint path {path!r} does not match its receipt identity"
            )
        declared.append(observed)

    if [str(item["path"]) for item in declared] != sorted(seen):
        raise PackageError("checkpoint changed_paths must be sorted by path")
    changed_paths = git_changed_paths(repository, base_commit, content_commit)
    if changed_paths != sorted(seen):
        missing = sorted(set(changed_paths) - seen)
        extra = sorted(seen - set(changed_paths))
        detail = "; ".join(
            item
            for item in (
                f"undeclared={','.join(missing[:5])}" if missing else "",
                f"not_changed={','.join(extra[:5])}" if extra else "",
            )
            if item
        )
        raise PackageError(
            "checkpoint receipt changed_paths does not exactly match Git diff"
            + (f": {detail}" if detail else "")
        )
    return {
        "status": "PASS",
        "schema": EGA_SEMANTIC_RECEIPT_SCHEMA,
        "base_commit": base_commit,
        "base_tree": base_tree,
        "content_commit": content_commit,
        "content_tree": content_tree,
        "release_commit": release_commit,
        "release_tree": resolve_commit(repository, release_commit)[1],
        "release_after_content_paths": release_after_content_paths,
        "scope": {
            "closed": closed_scope,
            "continuation": continuation,
        },
        "changed_path_count": len(declared),
        "changed_paths": declared,
        "git_diff_exact": True,
    }


def validate_ega_source_checkpoint_receipt(
    repository: Path,
    receipt: Mapping[str, Any],
    *,
    checkpoint_receipt_identity: Mapping[str, Any],
    build_commit: str,
    release_commit: str,
    build_source_checkpoint: Any,
) -> dict[str, Any]:
    """Validate a source-changing EGA checkpoint from independent Git bytes."""

    if receipt.get("schema") != EGA_SOURCE_RECEIPT_SCHEMA:
        raise PackageError("EGA source checkpoint has an unsupported schema")
    if receipt.get("status") != "PASS_SOURCE_CHECKPOINT":
        raise PackageError("EGA source checkpoint status is not PASS_SOURCE_CHECKPOINT")

    base = receipt.get("base")
    content = receipt.get("content")
    if not isinstance(base, Mapping) or set(base) != {"commit", "tree"}:
        raise PackageError("EGA source checkpoint has an invalid base binding")
    if not isinstance(content, Mapping) or set(content) != {
        "commit", "tree", "parent"
    }:
        raise PackageError("EGA source checkpoint has an invalid content binding")
    base_commit, base_tree, _ = resolve_commit(repository, str(base.get("commit")))
    content_commit, content_tree, _ = resolve_commit(
        repository, str(content.get("commit"))
    )
    if str(base.get("tree")).lower() != base_tree:
        raise PackageError("EGA source checkpoint base tree does not match Git")
    if str(content.get("tree")).lower() != content_tree:
        raise PackageError("EGA source checkpoint content tree does not match Git")
    if content.get("parent") != base_commit:
        raise PackageError("EGA source checkpoint content parent is not its base")
    parent_row = git_output(
        repository, "rev-list", "--parents", "-n", "1", content_commit
    ).split()
    if parent_row != [content_commit, base_commit]:
        raise PackageError("EGA source checkpoint is not an exact single-parent step")

    source_unit = receipt.get("source_unit")
    source_unit_keys = {
        "name", "next_source_unit", "label", "official_tag", "dependencies"
    }
    if not isinstance(source_unit, Mapping) or set(source_unit) != source_unit_keys:
        raise PackageError("EGA source checkpoint has an invalid source unit")
    if dict(source_unit) != EGA_SOURCE_UNIT:
        raise PackageError("EGA source checkpoint is not the exact 6.6.4 source unit")
    unit_name = source_unit.get("name")
    next_unit = source_unit.get("next_source_unit")
    if not isinstance(unit_name, str) or not isinstance(next_unit, str):
        raise PackageError("EGA source checkpoint has invalid source-unit names")
    if ega_source_unit_order(next_unit) <= ega_source_unit_order(unit_name):
        raise PackageError("EGA source continuation does not advance")
    label = source_unit.get("label")
    official_tag = source_unit.get("official_tag")
    dependencies = source_unit.get("dependencies")
    if (
        not isinstance(label, str)
        or not label
        or not isinstance(official_tag, str)
        or re.fullmatch(r"[0-9A-Z]{4}", official_tag) is None
        or not isinstance(dependencies, list)
        or not dependencies
        or any(
            not isinstance(item, str) or re.fullmatch(r"[0-9A-Z]{4}", item) is None
            for item in dependencies
        )
        or len(dependencies) != len(set(dependencies))
    ):
        raise PackageError("EGA source checkpoint has invalid tag/dependency evidence")

    inputs = receipt.get("inputs")
    if not isinstance(inputs, Mapping) or set(inputs) != EGA_SOURCE_INPUT_RECEIPT_ROLES:
        raise PackageError("EGA source checkpoint has invalid immutable inputs")
    normalized_inputs: dict[str, dict[str, Any]] = {}
    parsed_inputs: dict[str, Mapping[str, Any]] = {}
    input_receipt_paths: set[str] = set()
    for role in sorted(EGA_SOURCE_INPUT_RECEIPT_ROLES):
        raw_identity = inputs.get(role)
        if not isinstance(raw_identity, Mapping):
            raise PackageError(f"EGA source checkpoint lacks {role}")
        path = raw_identity.get("path")
        if not isinstance(path, str) or not path:
            raise PackageError(f"EGA source checkpoint has an invalid {role} path")
        if path != EGA_SOURCE_INPUT_RECEIPT_PATHS[role]:
            raise PackageError(f"EGA source checkpoint has an unexpected {role} path")
        safe_member_name(path, directory_allowed=False)
        normalized_inputs[role] = declared_blob_identity(
            repository,
            commit=content_commit,
            path=path,
            value=raw_identity,
            role=f"EGA source {role}",
            include_path=True,
        )
        normalized_inputs[role]["path"] = path
        raw_input = git_bytes(
            repository,
            "cat-file",
            "blob",
            str(normalized_inputs[role]["git_blob"]),
        )
        try:
            parsed_input = json.loads(raw_input.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise PackageError(f"EGA source {role} is not canonical JSON") from exc
        expected_schema, expected_status = EGA_SOURCE_INPUT_RECEIPT_SCHEMAS[role]
        if (
            not isinstance(parsed_input, Mapping)
            or parsed_input.get("schema") != expected_schema
            or parsed_input.get("status") != expected_status
        ):
            raise PackageError(f"EGA source {role} schema/status is invalid")
        parsed_inputs[role] = parsed_input
        input_receipt_paths.add(path)
    if len(input_receipt_paths) != len(EGA_SOURCE_INPUT_RECEIPT_ROLES):
        raise PackageError("EGA source checkpoint repeats an immutable input path")

    implementation_input = parsed_inputs["implementation_receipt"]
    review_input = parsed_inputs["independent_review"]
    historical_requested = implementation_input.get("base_commit")
    if (
        not isinstance(historical_requested, str)
        or FULL_SHA_RE.fullmatch(historical_requested) is None
        or review_input.get("base_commit") != historical_requested
    ):
        raise PackageError("EGA source immutable inputs disagree on their historical base")
    historical_commit, _historical_tree, _ = resolve_commit(
        repository, historical_requested
    )
    if tuple(implementation_input.get("write_boundary", ())) != (
        EGA_SOURCE_EXPECTED_WRITE_BOUNDARY
    ):
        raise PackageError("EGA source implementation write boundary changed")
    implementation_scope = implementation_input.get("scope")
    if (
        not isinstance(implementation_scope, Mapping)
        or implementation_scope.get("source_unit") != EGA_SOURCE_UNIT["name"]
        or implementation_scope.get("next_source_unit")
        != EGA_SOURCE_UNIT["next_source_unit"]
        or review_input.get("source_unit") != EGA_SOURCE_UNIT["name"]
        or review_input.get("next_source_unit")
        != EGA_SOURCE_UNIT["next_source_unit"]
    ):
        raise PackageError("EGA source immutable input scope changed")
    expected_implementation_receipt = {
        "path": EGA_SOURCE_INPUT_RECEIPT_PATHS["implementation_receipt"],
        "bytes": normalized_inputs["implementation_receipt"]["bytes"],
        "sha256": normalized_inputs["implementation_receipt"]["sha256"],
    }
    if (
        review_input.get("implementation_receipt")
        != expected_implementation_receipt
        or review_input.get("build_performed") is not False
        or review_input.get("visual_review_performed") is not False
        or review_input.get("publication_performed") is not False
    ):
        raise PackageError("EGA source independent review contract changed")

    def validate_implementation_surface_inventory(
        value: Any,
        *,
        commit: str,
        role: str,
    ) -> None:
        if not isinstance(value, list) or len(value) != len(
            EGA_SOURCE_IMPLEMENTATION_SURFACES
        ):
            raise PackageError(f"EGA source implementation {role} inventory changed")
        expected: list[dict[str, Any]] = []
        for path in EGA_SOURCE_IMPLEMENTATION_SURFACES:
            identity = git_blob_identity(repository, commit, path)
            expected.append(
                {
                    "path": path,
                    "bytes": identity["bytes"],
                    "sha256": identity["sha256"],
                }
            )
        if value != expected:
            raise PackageError(f"EGA source implementation {role} identities changed")

    validate_implementation_surface_inventory(
        implementation_input.get("preimages"),
        commit=historical_commit,
        role="preimage",
    )
    validate_implementation_surface_inventory(
        implementation_input.get("postimages"),
        commit=content_commit,
        role="postimage",
    )

    raw_changed = receipt.get("changed_paths")
    if not isinstance(raw_changed, list) or not raw_changed:
        raise PackageError("EGA source checkpoint changed_paths must be nonempty")
    actual_paths = git_changed_paths(repository, base_commit, content_commit)
    normalized_changes: list[dict[str, Any]] = []
    seen_paths: set[str] = set()
    for index, raw_item in enumerate(raw_changed, start=1):
        if not isinstance(raw_item, Mapping) or set(raw_item) != {
            "path", "change", "base", "content"
        }:
            raise PackageError(f"invalid EGA source changed-path row {index}")
        path = raw_item.get("path")
        if not isinstance(path, str) or not path:
            raise PackageError(f"EGA source changed-path row {index} lacks a path")
        validate_ega_source_path(path)
        if path in seen_paths:
            raise PackageError("EGA source checkpoint repeats a changed path")
        seen_paths.add(path)
        try:
            content_identity = git_blob_identity(repository, content_commit, path)
        except PackageError as exc:
            raise PackageError(
                f"EGA source checkpoint deletes or non-blob-changes {path!r}"
            ) from exc
        try:
            base_identity: dict[str, Any] | None = git_blob_identity(
                repository, base_commit, path
            )
        except PackageError:
            base_identity = None
        change = "added" if base_identity is None else "modified"
        if raw_item.get("change") != change:
            raise PackageError(f"EGA source change class mismatch: {path}")
        if change == "added":
            if raw_item.get("base") is not None:
                raise PackageError(f"added EGA source path declares a base: {path}")
            normalized_base = None
        else:
            normalized_base = declared_blob_identity(
                repository,
                commit=base_commit,
                path=path,
                value=raw_item.get("base"),
                role=f"EGA source base {path}",
            )
            normalized_base.pop("path", None)
        normalized_content = declared_blob_identity(
            repository,
            commit=content_commit,
            path=path,
            value=raw_item.get("content"),
            role=f"EGA source content {path}",
        )
        normalized_content.pop("path", None)
        normalized_changes.append(
            {
                "path": path,
                "change": change,
                "base": normalized_base,
                "content": normalized_content,
            }
        )
    if [row["path"] for row in normalized_changes] != sorted(seen_paths):
        raise PackageError("EGA source changed_paths must be sorted by path")
    if actual_paths != sorted(seen_paths):
        raise PackageError("EGA source changed_paths does not equal the exact Git diff")
    changed_by_path = {str(row["path"]): row for row in normalized_changes}
    if set(EGA_SOURCE_DOSSIER_PATHS) | {EGA_SOURCE_ROOT_PATH} != (
        seen_paths - input_receipt_paths
    ):
        raise PackageError("EGA source checkpoint does not contain its exact source set")
    for role, identity in normalized_inputs.items():
        row = changed_by_path[str(identity["path"])]
        expected = {key: identity[key] for key in ("bytes", "sha256", "git_blob")}
        if row["content"] != expected:
            raise PackageError(f"{role} does not match its changed-path row")

    root_change = receipt.get("root_change")
    required_root_keys = {
        "path", "label", "official_tag", "base_file", "content_file",
        "preimage_block", "postimage_block", "proof", "statement",
        "outside_block_unchanged",
    }
    if not isinstance(root_change, Mapping) or set(root_change) != required_root_keys:
        raise PackageError("EGA source checkpoint has an invalid root-change contract")
    if (
        root_change.get("path") != EGA_SOURCE_ROOT_PATH
        or root_change.get("label") != label
        or root_change.get("official_tag") != official_tag
        or root_change.get("outside_block_unchanged") is not True
    ):
        raise PackageError("EGA source root change is not bound to its source unit")
    root_row = changed_by_path[EGA_SOURCE_ROOT_PATH]
    if root_change.get("base_file") != root_row["base"]:
        raise PackageError("EGA source root base-file identity mismatch")
    if root_change.get("content_file") != root_row["content"]:
        raise PackageError("EGA source root content-file identity mismatch")
    root_before = git_bytes(
        repository, "cat-file", "blob", str(root_row["base"]["git_blob"])
    )
    root_after = git_bytes(
        repository, "cat-file", "blob", str(root_row["content"]["git_blob"])
    )
    pre_block = root_change.get("preimage_block")
    post_block = root_change.get("postimage_block")
    proof = root_change.get("proof")
    for role, value in (
        ("preimage block", pre_block), ("postimage block", post_block)
    ):
        if (
            not isinstance(value, Mapping)
            or set(value) != {"offset", "bytes", "sha256"}
            or type(value.get("offset")) is not int
            or value["offset"] < 0
            or type(value.get("bytes")) is not int
            or value["bytes"] < 1
            or not isinstance(value.get("sha256"), str)
            or re.fullmatch(r"[0-9A-Fa-f]{64}", value["sha256"]) is None
        ):
            raise PackageError(f"EGA source checkpoint has an invalid {role}")
    if (
        not isinstance(proof, Mapping)
        or set(proof) != {"bytes", "sha256"}
        or type(proof.get("bytes")) is not int
        or proof["bytes"] < 1
        or not isinstance(proof.get("sha256"), str)
        or re.fullmatch(r"[0-9A-Fa-f]{64}", proof["sha256"]) is None
    ):
        raise PackageError("EGA source checkpoint has an invalid proof identity")
    if pre_block["offset"] != post_block["offset"]:
        raise PackageError("EGA source preimage/postimage block offsets differ")
    offset = int(pre_block["offset"])
    base_block = root_before[offset : offset + int(pre_block["bytes"])]
    content_block = root_after[offset : offset + int(post_block["bytes"])]
    if (
        len(base_block) != pre_block["bytes"]
        or sha256_bytes(base_block) != str(pre_block["sha256"]).upper()
        or len(content_block) != post_block["bytes"]
        or sha256_bytes(content_block) != str(post_block["sha256"]).upper()
    ):
        raise PackageError("EGA source proof block identity does not match Git bytes")
    if (
        root_before[:offset] != root_after[:offset]
        or root_before[offset + len(base_block) :]
        != root_after[offset + len(content_block) :]
    ):
        raise PackageError("EGA source bytes outside the declared proof block changed")
    statement = root_change.get("statement")
    if (
        not isinstance(statement, Mapping)
        or set(statement) != {"base", "content", "unchanged"}
        or statement.get("unchanged") is not True
        or statement.get("base") != statement.get("content")
        or not isinstance(statement.get("base"), Mapping)
        or set(statement["base"]) != {"bytes", "sha256"}
        or type(statement["base"].get("bytes")) is not int
        or statement["base"]["bytes"] < 1
        or not isinstance(statement["base"].get("sha256"), str)
        or re.fullmatch(r"[0-9A-Fa-f]{64}", statement["base"]["sha256"]) is None
    ):
        raise PackageError("EGA source checkpoint has invalid statement evidence")
    end_statement = int(statement["base"]["bytes"])
    base_statement = base_block[:end_statement]
    content_statement = content_block[:end_statement]
    if (
        base_statement != content_statement
        or len(base_statement) != end_statement
        or sha256_bytes(base_statement) != str(statement["base"]["sha256"]).upper()
        or not base_statement.rstrip(b"\n").endswith(b"\\end{lemma}")
    ):
        raise PackageError("EGA source lemma statement or label changed")
    base_proof = base_block[end_statement:]
    content_proof = content_block[end_statement:]
    if base_proof != b"\\begin{proof}\nOmitted.\n\\end{proof}\n":
        raise PackageError("EGA source proof preimage is not the unique omitted proof")
    if (
        content_proof.count(b"\\begin{proof}\n") != 1
        or not content_proof.endswith(b"\\end{proof}\n")
        or proof
        != {"bytes": len(content_proof), "sha256": sha256_bytes(content_proof)}
    ):
        raise PackageError("EGA source proof postimage is not exactly hash-bound")
    old_span, new_span, replacement_offset = single_replacement_span(
        root_before, root_after
    )
    proof_start = offset + end_statement
    proof_end = offset + len(base_block)
    if (
        not old_span
        or not new_span
        or replacement_offset < proof_start
        or replacement_offset + len(old_span) > proof_end
    ):
        raise PackageError("EGA source root file has more than the one proof replacement")
    reverse = (
        root_after[:replacement_offset]
        + old_span
        + root_after[replacement_offset + len(new_span) :]
    )
    if reverse != root_before:
        raise PackageError("EGA source proof replacement does not reverse exactly")

    expected_review_root = {
        "path": EGA_SOURCE_ROOT_PATH,
        "bytes": root_row["content"]["bytes"],
        "sha256": root_row["content"]["sha256"],
        "statement_and_tag_01K5_unchanged": True,
        "only_omitted_proof_replaced": True,
        "surrounding_bytes_unchanged": True,
    }
    if review_input.get("root_source") != expected_review_root:
        raise PackageError("EGA source independent review root binding changed")

    ledger_appends = receipt.get("ledger_appends")
    if not isinstance(ledger_appends, list) or len(ledger_appends) != 4:
        raise PackageError("EGA source checkpoint lacks four ledger appends")
    ledger_paths: set[str] = set()
    parsed_ledger_rows: dict[str, list[dict[str, str]]] = {}
    appended_ledger_rows: dict[str, list[dict[str, str]]] = {}
    expected_ledger_fields = {
        "path", "id_field", "headers", "row_counts", "new_ids", "base",
        "content", "append", "prefix_byte_identical", "ids_contiguous",
        "supersedes_references_strictly_prior",
    }
    for raw_ledger in ledger_appends:
        if not isinstance(raw_ledger, Mapping) or set(raw_ledger) != expected_ledger_fields:
            raise PackageError("EGA source checkpoint has a malformed ledger append")
        ledger_path = raw_ledger.get("path")
        if (
            not isinstance(ledger_path, str)
            or ledger_path in ledger_paths
            or ledger_path not in EGA_SOURCE_LEDGER_CONTRACTS
            or raw_ledger.get("prefix_byte_identical") is not True
        ):
            raise PackageError("EGA source checkpoint has an invalid ledger path")
        ledger_paths.add(ledger_path)
        contract = EGA_SOURCE_LEDGER_CONTRACTS[ledger_path]
        expected_row_count = {
            "base": contract["prefix_rows"],
            "appended": len(contract["new_ids"]),
            "content": contract["prefix_rows"] + len(contract["new_ids"]),
        }
        if (
            raw_ledger.get("id_field") != contract["id_field"]
            or raw_ledger.get("headers") != list(contract["fieldnames"])
            or raw_ledger.get("row_counts") != expected_row_count
            or raw_ledger.get("new_ids") != list(contract["new_ids"])
            or raw_ledger.get("ids_contiguous") is not True
            or raw_ledger.get("supersedes_references_strictly_prior") is not True
        ):
            raise PackageError(f"EGA source ledger contract changed: {ledger_path}")
        ledger_row = changed_by_path[ledger_path]
        if raw_ledger.get("base") != ledger_row["base"] or raw_ledger.get(
            "content"
        ) != ledger_row["content"]:
            raise PackageError(f"EGA source ledger identity mismatch: {ledger_path}")
        before = git_bytes(
            repository, "cat-file", "blob", str(ledger_row["base"]["git_blob"])
        )
        after = git_bytes(
            repository, "cat-file", "blob", str(ledger_row["content"]["git_blob"])
        )
        append = raw_ledger.get("append")
        appended = after[len(before) :]
        if (
            not after.startswith(before)
            or append
            != {"bytes": len(appended), "sha256": sha256_bytes(appended)}
        ):
            raise PackageError(f"EGA source ledger append is not exact: {ledger_path}")
        _, base_rows = parse_ega_csv_bytes(
            before,
            path=ledger_path,
            expected_fieldnames=contract["fieldnames"],
        )
        _, content_rows = parse_ega_csv_bytes(
            after,
            path=ledger_path,
            expected_fieldnames=contract["fieldnames"],
        )
        prefix_rows = int(contract["prefix_rows"])
        id_field = str(contract["id_field"])
        base_ids = [row[id_field] for row in base_rows]
        content_ids = [row[id_field] for row in content_rows]
        if (
            len(base_rows) != prefix_rows
            or len(content_rows) != prefix_rows + len(contract["new_ids"])
            or content_rows[:prefix_rows] != base_rows
            or any(not value for value in base_ids + content_ids)
            or len(base_ids) != len(set(base_ids))
            or len(content_ids) != len(set(content_ids))
            or content_ids[prefix_rows:] != list(contract["new_ids"])
        ):
            raise PackageError(f"EGA source ledger parsed append changed: {ledger_path}")
        parsed_ledger_rows[ledger_path] = content_rows
        appended_ledger_rows[ledger_path] = content_rows[prefix_rows:]
    if ledger_paths != set(EGA_SOURCE_LEDGER_CONTRACTS):
        raise PackageError("EGA source checkpoint does not bind the exact four ledgers")
    validate_ega_ledger_cross_references(appended_ledger_rows)
    implementation_append_bindings = implementation_input.get("append_bindings")
    if not isinstance(implementation_append_bindings, list):
        raise PackageError("EGA source implementation lacks ledger append bindings")
    implementation_by_path = {
        item.get("path"): item
        for item in implementation_append_bindings
        if isinstance(item, Mapping) and isinstance(item.get("path"), str)
    }
    if set(implementation_by_path) != set(EGA_SOURCE_LEDGER_CONTRACTS):
        raise PackageError("EGA source implementation ledger inventory changed")
    ledger_by_path = {str(item["path"]): item for item in ledger_appends}
    for ledger_path in EGA_SOURCE_LEDGER_CONTRACTS:
        claimed = implementation_by_path[ledger_path]
        observed = ledger_by_path[ledger_path]
        if claimed != {
            "path": ledger_path,
            "bytes": observed["content"]["bytes"],
            "sha256": observed["content"]["sha256"],
            "append_bytes": observed["append"]["bytes"],
            "append_sha256": observed["append"]["sha256"],
        }:
            raise PackageError(
                f"EGA source implementation ledger binding changed: {ledger_path}"
            )
    ledger_semantics = receipt.get("ledger_semantics")
    expected_row_counts = {
        path: {
            "base": contract["prefix_rows"],
            "appended": len(contract["new_ids"]),
            "content": contract["prefix_rows"] + len(contract["new_ids"]),
        }
        for path, contract in EGA_SOURCE_LEDGER_CONTRACTS.items()
    }
    if (
        not isinstance(ledger_semantics, Mapping)
        or ledger_semantics.get("row_counts") != expected_row_counts
        or any(
            ledger_semantics.get(flag) is not True
            for flag in (
                "headers_exact", "ids_contiguous", "cross_references_exact",
                "official_tag_joins_unique", "counts_cross_bound",
            )
        )
    ):
        raise PackageError("EGA source checkpoint ledger semantics are incomplete")

    readme_change = receipt.get("readme_change")
    readme_row = changed_by_path["ega/README.md"]
    intended_branch = readme_change.get("intended_ega_source_branch") if isinstance(
        readme_change, Mapping
    ) else None
    insertion = readme_change.get("ega_i_6_6_4_insertion") if isinstance(
        readme_change, Mapping
    ) else None
    if (
        not isinstance(readme_change, Mapping)
        or readme_change.get("path") != "ega/README.md"
        or readme_change.get("base_file") != readme_row["base"]
        or readme_change.get("content_file") != readme_row["content"]
        or not isinstance(intended_branch, Mapping)
        or intended_branch.get("outside_bytes_unchanged") is not True
        or not isinstance(insertion, Mapping)
        or insertion.get("preimage_occurrences") != 0
        or insertion.get("postimage_occurrences") != 1
        or insertion.get("exactly_once_between_stable_anchors") is not True
        or insertion.get("contained_in_intended_ega_source_branch") is not True
    ):
        raise PackageError("EGA source README placement evidence is incomplete")

    unchanged = receipt.get("unchanged_surfaces")
    expected_unchanged_keys = {
        "other_root_tex", "tags_tree", "tags_file", "registry_tree",
        "composition_receipt",
    }
    if not isinstance(unchanged, Mapping) or set(unchanged) != expected_unchanged_keys:
        raise PackageError("EGA source checkpoint lacks unchanged-surface evidence")
    base_root_tex = git_root_tex_blobs(repository, base_commit)
    content_root_tex = git_root_tex_blobs(repository, content_commit)
    other_root = unchanged.get("other_root_tex")
    if not isinstance(other_root, Mapping):
        raise PackageError("EGA source checkpoint lacks other-root-TeX evidence")
    declared_other = other_root.get("identities")
    if not isinstance(declared_other, list):
        raise PackageError("EGA source checkpoint has invalid root-TeX identities")
    declared_root_paths = {
        item["path"]
        for item in declared_other
        if isinstance(item, Mapping) and isinstance(item.get("path"), str)
    }
    if (
        len(declared_root_paths) != len(declared_other)
        or set(base_root_tex) != set(content_root_tex)
        or set(base_root_tex) != {EGA_SOURCE_ROOT_PATH, *declared_root_paths}
    ):
        raise PackageError("EGA source root-TeX inventory changed")
    expected_other = [
        {"path": path, "git_blob": base_root_tex[path]}
        for path in sorted(base_root_tex)
        if path != EGA_SOURCE_ROOT_PATH
    ]
    other_manifest_sha = sha256_bytes(
        json.dumps(expected_other, sort_keys=True, separators=(",", ":")).encode(
            "utf-8"
        )
    )
    if (
        set(other_root) != {
            "root_tex_count", "unchanged_count", "only_changed_path",
            "identity_manifest_sha256", "identities",
        }
        or other_root.get("identity_manifest_sha256") != other_manifest_sha
        or declared_other != expected_other
        or any(base_root_tex[path] != content_root_tex[path] for path in base_root_tex
               if path != EGA_SOURCE_ROOT_PATH)
        or other_root.get("root_tex_count") != len(base_root_tex)
        or other_root.get("unchanged_count") != len(expected_other)
        or other_root.get("only_changed_path") != EGA_SOURCE_ROOT_PATH
    ):
        raise PackageError("EGA source other-root-TeX evidence does not match Git")
    for tree_role, path in (
        ("tags_tree", "tags"), ("registry_tree", "ai-integrated/registry")
    ):
        tree_binding = unchanged.get(tree_role)
        if not isinstance(tree_binding, Mapping) or tree_binding.get("unchanged") is not True:
            raise PackageError(f"EGA source checkpoint lacks {tree_role} preservation")
        observed_base = git_output(
            repository, "rev-parse", "--verify", f"{base_commit}:{path}"
        ).lower()
        observed_content = git_output(
            repository, "rev-parse", "--verify", f"{content_commit}:{path}"
        ).lower()
        if (
            observed_base != observed_content
            or tree_binding.get("base_git_tree") != observed_base
            or tree_binding.get("content_git_tree") != observed_content
            or (tree_role == "registry_tree" and tree_binding.get("path") != path)
        ):
            raise PackageError(f"EGA source {tree_role} changed or is misbound")
    for file_role, path in (
        ("tags_file", "tags/tags"),
        ("composition_receipt", "validation/composition-current.json"),
    ):
        file_binding = unchanged.get(file_role)
        if (
            not isinstance(file_binding, Mapping)
            or file_binding.get("path") != path
            or file_binding.get("unchanged") is not True
        ):
            raise PackageError(f"EGA source checkpoint lacks {file_role} preservation")
        declared_base = declared_blob_identity(
            repository, commit=base_commit, path=path, value=file_binding.get("base"),
            role=f"EGA source {file_role} base",
        )
        declared_content = declared_blob_identity(
            repository, commit=content_commit, path=path,
            value=file_binding.get("content"), role=f"EGA source {file_role} content",
        )
        if declared_base["git_blob"] != declared_content["git_blob"]:
            raise PackageError(f"EGA source {file_role} changed")

    checks = receipt.get("checks")
    required_checks = {
        "schema_status", "base_content_topology", "exact_changed_path_diff",
        "tooling_identities_bound", "continuation_is_EGA_I_6_6_5",
        "no_post_content_source_drift_at_generation",
    }
    if (
        not isinstance(checks, list)
        or any(not isinstance(item, str) or not item for item in checks)
        or len(checks) != len(set(checks))
        or not required_checks.issubset(checks)
    ):
        raise PackageError("EGA source checkpoint lacks required checks")
    claim = receipt.get("claim")
    if (
        not isinstance(claim, str)
        or not claim
        or any(term not in claim for term in ("does not claim", "build", "visual QA", "publication", "public readback"))
    ):
        raise PackageError("EGA source checkpoint overstates its completed gates")
    authority = receipt.get("authority")
    counts = receipt.get("counts")
    if not isinstance(authority, Mapping) or not isinstance(counts, Mapping):
        raise PackageError("EGA source checkpoint lacks authority/count evidence")
    if (
        dict(authority) != EGA_SOURCE_AUTHORITY
        or implementation_input.get("authority") != EGA_SOURCE_AUTHORITY
    ):
        raise PackageError("EGA source checkpoint authority identities changed")
    authority_binding = receipt.get("authority_binding")
    if (
        not isinstance(authority_binding, Mapping)
        or authority_binding.get(
            "authority_and_source_slice_exactly_cross_bound"
        ) is not True
    ):
        raise PackageError("EGA source checkpoint authority cross-binding is missing")
    recomputed_counts = recompute_ega_source_counts(
        repository,
        content_commit=content_commit,
        ledger_rows=parsed_ledger_rows,
    )
    if (
        set(counts) != set(EGA_SOURCE_COUNTS)
        or any(type(counts[key]) is not int for key in EGA_SOURCE_COUNTS)
        or dict(counts) != EGA_SOURCE_COUNTS
        or implementation_input.get("counts") != EGA_SOURCE_COUNTS
        or recomputed_counts != EGA_SOURCE_COUNTS
    ):
        raise PackageError("EGA source checkpoint recomputed counts changed")
    historical_rebind = receipt.get("historical_rebind")
    expected_historical_rebind = {
        "implementation_receipt_asserted_base": historical_commit,
        "actual_integration_base": base_commit,
        "historical_base_is_ancestor": True,
        "eight_preimages_byte_identical_at_both_bases": True,
    }
    historical_base = git_output(
        repository, "merge-base", historical_commit, base_commit
    ).lower()
    if not isinstance(historical_rebind, Mapping) or dict(
        historical_rebind
    ) != expected_historical_rebind or historical_base != historical_commit:
        raise PackageError("EGA source checkpoint historical rebind is invalid")
    require_path_blob_equivalence(
        repository,
        first_commit=historical_commit,
        second_commit=base_commit,
        paths=EGA_SOURCE_IMPLEMENTATION_SURFACES,
        relation="EGA source historical rebind",
    )
    scope = receipt.get("scope")
    new_slice = scope.get("new_slice") if isinstance(scope, Mapping) else None
    root_completion = new_slice.get("root_proof_completion") if isinstance(
        new_slice, Mapping
    ) else None
    if (
        not isinstance(scope, Mapping)
        or scope.get("new_reviewed_slice_key") != "ega:I.6.6.4"
        or scope.get("prior_reviewed_slices_preserved") is not True
        or scope.get("statement_snapshot_recomputed") is not True
        or scope.get("residual_snapshot_recomputed") is not True
        or not isinstance(root_completion, Mapping)
        or root_completion.get("path") != EGA_SOURCE_ROOT_PATH
        or root_completion.get("label") != label
        or root_completion.get("official_tag") != official_tag
        or root_completion.get("statement_changed") is not False
        or root_completion.get("dependencies") != EGA_SOURCE_UNIT["dependencies"]
        or root_completion.get("proof_bytes") != proof["bytes"]
        or root_completion.get("proof_sha256") != proof["sha256"]
    ):
        raise PackageError("EGA source checkpoint source scope is inconsistent")
    if receipt.get("validation_scope") != {
        "source_and_review_checkpoint": "PASS",
        "tex_pdf_build": "NOT_CLAIMED_HERE",
        "visual_qa": "NOT_CLAIMED_HERE",
        "publication": "NOT_CLAIMED_HERE",
        "anonymous_public_readback": "NOT_CLAIMED_HERE",
    }:
        raise PackageError("EGA source checkpoint validation scope is untruthful")

    checkpoint_path = checkpoint_receipt_identity.get("path")
    if checkpoint_path != EGA_SOURCE_CHECKPOINT_PATH:
        raise PackageError("EGA source checkpoint lacks its receipt path binding")
    allowed_output_changes = [
        {"path": EGA_SOURCE_CHECKPOINT_PATH, "change": "added"}
    ]
    repository_state_contract = receipt.get("repository_state_contract")
    if (
        not isinstance(repository_state_contract, Mapping)
        or type(repository_state_contract.get("validated")) is not bool
        or repository_state_contract != {
            "content_commit": content_commit,
            "content_tree": content_tree,
            "required_head_relation": (
                "content_commit_or_receipt_only_metadata_descendant"
            ),
            "allowed_changes": allowed_output_changes,
            "validated": True,
        }
    ):
        raise PackageError("EGA source checkpoint repository-state contract changed")
    post_content_contract = receipt.get("post_content_metadata_contract")
    if (
        not isinstance(post_content_contract, Mapping)
        or type(post_content_contract.get("source_drift")) is not bool
        or post_content_contract != {
            "allowed_changes": allowed_output_changes,
            "source_drift": False,
        }
    ):
        raise PackageError("EGA source checkpoint has an invalid metadata suffix contract")

    checkpoint_at_build = declared_blob_identity(
        repository,
        commit=build_commit,
        path=checkpoint_path,
        value=checkpoint_receipt_identity,
        role="EGA source checkpoint receipt",
        include_path=True,
    )
    checkpoint_at_build["path"] = checkpoint_path

    tooling = receipt.get("tooling")
    if not isinstance(tooling, Mapping) or set(tooling) != {"writer", "tests"}:
        raise PackageError("EGA source checkpoint lacks exact tooling identities")
    raw_writer = tooling.get("writer")
    raw_tests = tooling.get("tests")
    if not isinstance(raw_writer, Mapping) or not isinstance(raw_tests, list) or not raw_tests:
        raise PackageError("EGA source checkpoint has malformed tooling identities")
    normalized_tooling: list[dict[str, Any]] = []
    for index, raw_tool in enumerate([raw_writer, *raw_tests]):
        if not isinstance(raw_tool, Mapping) or set(raw_tool) != {
            "path", "bytes", "sha256", "git_blob", "committed_at_content"
        }:
            raise PackageError("EGA source checkpoint tooling identity has invalid fields")
        expected_path = (
            "tools/write_ega_source_checkpoint.py"
            if index == 0
            else "tests/test_ega_source_checkpoint.py"
        )
        if raw_tool.get("path") != expected_path or raw_tool.get(
            "committed_at_content"
        ) is not True:
            raise PackageError("EGA source checkpoint tooling path/topology is invalid")
        observed_content = git_blob_identity(repository, content_commit, expected_path)
        observed = git_blob_identity(repository, build_commit, expected_path)
        if (
            raw_tool.get("bytes") != observed["bytes"]
            or str(raw_tool.get("sha256", "")).upper() != observed["sha256"]
            or raw_tool.get("git_blob") != observed["git_blob"]
            or observed_content != observed
        ):
            raise PackageError(f"EGA source tooling identity mismatch: {expected_path}")
        normalized_tooling.append(
            {**observed, "committed_at_content": True}
        )

    content_build_base = git_output(
        repository, "merge-base", content_commit, build_commit
    ).lower()
    if content_build_base != content_commit:
        raise PackageError("EGA source build does not descend from checkpoint content")
    content_build_paths = git_changed_paths(repository, content_commit, build_commit)
    if content_build_paths != [checkpoint_path]:
        unexpected = sorted(set(content_build_paths) - {checkpoint_path})
        raise PackageError(
            "EGA source post-content suffix is not the exact checkpoint receipt"
            + (": " + ", ".join(unexpected[:5]) if unexpected else "")
        )
    try:
        git_blob_identity(repository, content_commit, checkpoint_path)
    except PackageError:
        pass
    else:
        raise PackageError("EGA source checkpoint receipt is not an added output")

    protected_paths = set(content_root_tex) | seen_paths
    protected_content_identities = [
        git_blob_identity(repository, content_commit, path)
        for path in sorted(protected_paths)
    ]
    protected_content_tuple_sha = sha256_bytes(
        (
            json.dumps(
                protected_content_identities,
                sort_keys=True,
                separators=(",", ":"),
            )
            + "\n"
        ).encode("utf-8")
    )
    protected_content_build = require_path_blob_equivalence(
        repository,
        first_commit=content_commit,
        second_commit=build_commit,
        paths=protected_paths,
        relation="EGA source content-to-build",
    )
    protected_content_release = require_path_blob_equivalence(
        repository,
        first_commit=content_commit,
        second_commit=release_commit,
        paths=protected_paths,
        relation="EGA source content-to-release",
    )

    build_release_base = git_output(
        repository, "merge-base", build_commit, release_commit
    ).lower()
    if build_release_base != build_commit:
        raise PackageError("EGA source release does not descend from its build")
    build_release_paths = git_changed_paths(repository, build_commit, release_commit)
    allowed_build_release = EGA_SOURCE_POST_BUILD_METADATA_PATHS
    disallowed_release = [
        path for path in build_release_paths
        if path not in allowed_build_release
        or PurePosixPath(path).suffix.casefold() in {".tex", ".pdf"}
        or "registry" in PurePosixPath(path).parts
        or "tags" in PurePosixPath(path).parts
        or "leases" in tuple(part.casefold() for part in PurePosixPath(path).parts)
        or re.search(r"(?:^|[/_.-])composition(?=$|[/_.-])", path.casefold())
    ]
    if disallowed_release:
        raise PackageError(
            "EGA source post-build release changes an undeclared path: "
            + ", ".join(disallowed_release[:5])
        )

    tuple_sha = sha256_bytes(
        (json.dumps(normalized_changes, sort_keys=True, separators=(",", ":")) + "\n")
        .encode("utf-8")
    )
    expected_build_binding = {
        "schema": EGA_SOURCE_RECEIPT_SCHEMA,
        "status": "PASS_SOURCE_CHECKPOINT",
        "receipt": checkpoint_at_build,
        "base": {"commit": base_commit, "tree": base_tree},
        "content": {
            "commit": content_commit,
            "tree": content_tree,
            "parent": base_commit,
        },
        "source_unit": {key: source_unit[key] for key in sorted(source_unit)},
        "root_change": {
            key: (
                {nested: value[nested] for nested in sorted(value)}
                if isinstance(value := root_change[key], Mapping)
                else value
            )
            for key in sorted(root_change)
        },
        "implementation_receipt": normalized_inputs["implementation_receipt"],
        "independent_review": normalized_inputs["independent_review"],
        "tooling": {
            "writer": normalized_tooling[0],
            "tests": normalized_tooling[1:],
        },
        "changed_path_count": len(normalized_changes),
        "changed_paths_tuple_sha256": tuple_sha,
        "protected_content_path_count": len(protected_content_identities),
        "protected_content_paths_tuple_sha256": protected_content_tuple_sha,
        "post_content": {
            "head_commit": build_commit,
            "head_tree": resolve_commit(repository, build_commit)[1],
            "changed_paths": content_build_paths,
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
    extra_binding_keys = {
        "protected_input_count", "protected_input_roles",
        "protected_input_tuple_sha256", "external_authority_inputs",
    }
    if (
        not isinstance(build_source_checkpoint, Mapping)
        or set(build_source_checkpoint) != set(expected_build_binding) | extra_binding_keys
        or any(
            build_source_checkpoint.get(key) != value
            for key, value in expected_build_binding.items()
        )
    ):
        raise PackageError("build receipt source_checkpoint binding is not exact")
    protected_input_count = build_source_checkpoint.get("protected_input_count")
    protected_input_roles = build_source_checkpoint.get("protected_input_roles")
    if (
        type(protected_input_count) is not int
        or protected_input_count < len(protected_content_identities)
        or not isinstance(protected_input_roles, Mapping)
        or any(
            not isinstance(role, str) or not role or type(count) is not int or count < 1
            for role, count in protected_input_roles.items()
        )
        or sum(protected_input_roles.values()) != protected_input_count
        or not isinstance(build_source_checkpoint.get("protected_input_tuple_sha256"), str)
        or re.fullmatch(
            r"[0-9A-Fa-f]{64}",
            str(build_source_checkpoint.get("protected_input_tuple_sha256")),
        ) is None
        or not isinstance(build_source_checkpoint.get("external_authority_inputs"), list)
    ):
        raise PackageError("build receipt protected-input binding is invalid")

    return {
        "status": "PASS",
        "schema": EGA_SOURCE_RECEIPT_SCHEMA,
        "base_commit": base_commit,
        "base_tree": base_tree,
        "content_commit": content_commit,
        "content_tree": content_tree,
        "build_commit": build_commit,
        "build_tree": resolve_commit(repository, build_commit)[1],
        "release_commit": release_commit,
        "release_tree": resolve_commit(repository, release_commit)[1],
        "source_unit": dict(source_unit),
        "root_change": dict(root_change),
        "changed_path_count": len(normalized_changes),
        "changed_paths_tuple_sha256": tuple_sha,
        "protected_content_path_count": len(protected_content_identities),
        "protected_content_paths_tuple_sha256": protected_content_tuple_sha,
        "content_to_build_changed_paths": content_build_paths,
        "build_to_release_changed_paths": build_release_paths,
        "protected_content_to_build": protected_content_build,
        "protected_content_to_release": protected_content_release,
        "git_diff_exact": True,
        "source_drift": False,
    }


def validate_release_source_binding(
    repository: Path,
    *,
    release_commit: str,
    release_tree: str,
    build_receipt: Mapping[str, Any],
    profile: str = ERRATA_PROFILE,
    checkpoint_receipt: Mapping[str, Any] | None = None,
    checkpoint_receipt_identity: Mapping[str, Any] | None = None,
) -> dict[str, Any]:
    """Bind a later release commit to the exact source used by the PDF build."""

    source = build_receipt.get("source")
    if not isinstance(source, Mapping):
        raise PackageError("build receipt lacks a source identity")
    requested_build_commit = source.get("commit")
    requested_build_tree = source.get("tree")
    if not isinstance(requested_build_commit, str) or not FULL_SHA_RE.fullmatch(
        requested_build_commit
    ):
        raise PackageError("build receipt has an invalid source commit")
    if not isinstance(requested_build_tree, str) or not FULL_SHA_RE.fullmatch(
        requested_build_tree
    ):
        raise PackageError("build receipt has an invalid source tree")

    build_commit, build_tree, _ = resolve_commit(
        repository, requested_build_commit
    )
    if build_tree.lower() != requested_build_tree.lower():
        raise PackageError("build receipt source tree does not match Git")

    merge_base = git_output(repository, "merge-base", build_commit, release_commit)
    changed_paths = git_changed_paths(repository, build_commit, release_commit)
    if profile == EGA_SOURCE_PROFILE:
        if checkpoint_receipt is None or checkpoint_receipt_identity is None:
            raise PackageError("EGA source profile requires a checkpoint receipt")
        build_profile = build_receipt.get("build")
        build_stems = build_profile.get("stems") if isinstance(
            build_profile, Mapping
        ) else None
        if not isinstance(build_stems, list) or "schemes" not in build_stems:
            raise PackageError(
                "EGA source profile requires a fresh fixed-point schemes PDF"
            )
        checkpoint = validate_ega_source_checkpoint_receipt(
            repository,
            checkpoint_receipt,
            checkpoint_receipt_identity=checkpoint_receipt_identity,
            build_commit=build_commit,
            release_commit=release_commit,
            build_source_checkpoint=build_receipt.get("source_checkpoint"),
        )
        critical_equivalence = validate_build_critical_blob_equivalence(
            repository,
            build_commit=build_commit,
            release_commit=release_commit,
            build_receipt=build_receipt,
        )
        return {
            "status": "PASS",
            "build_commit": build_commit,
            "build_tree": build_tree,
            "release_commit": release_commit,
            "release_tree": release_tree,
            "release_descends_from_build": True,
            "build_source_relation": "strict_descendant_of_frozen_ega_content",
            "intervening_changed_path_count": len(changed_paths),
            "intervening_changed_paths": changed_paths,
            "build_relevant_intervening_changes": 0,
            "build_critical_equivalence": critical_equivalence,
            "profile": EGA_SOURCE_PROFILE,
            "ega_source_checkpoint": checkpoint,
        }
    if profile == EGA_SEMANTIC_PROFILE:
        if checkpoint_receipt is None:
            raise PackageError("EGA semantic profile requires a checkpoint receipt")
        checkpoint = validate_ega_semantic_checkpoint_receipt(
            repository,
            checkpoint_receipt,
            release_commit=release_commit,
        )
        critical_equivalence = validate_build_critical_blob_equivalence(
            repository,
            build_commit=build_commit,
            release_commit=release_commit,
            build_receipt=build_receipt,
        )
        release_descends_from_build = merge_base.lower() == build_commit.lower()
        return {
            "status": "PASS",
            "build_commit": build_commit,
            "build_tree": build_tree,
            "release_commit": release_commit,
            "release_tree": release_tree,
            "release_descends_from_build": release_descends_from_build,
            "build_source_relation": (
                "ancestor"
                if release_descends_from_build
                else "divergent_validation_branch_with_identical_build_critical_blobs"
            ),
            "intervening_changed_path_count": len(changed_paths),
            "intervening_changed_paths": changed_paths,
            "build_relevant_intervening_changes": 0,
            "build_critical_equivalence": critical_equivalence,
            "profile": EGA_SEMANTIC_PROFILE,
            "ega_semantic_checkpoint": checkpoint,
        }
    if profile != ERRATA_PROFILE:
        raise PackageError("unsupported preservation-package profile")
    if merge_base.lower() != build_commit.lower():
        raise PackageError(
            "release commit is not a descendant of the build source commit"
        )
    disallowed = [
        path
        for path in changed_paths
        if path not in NON_BUILD_RELEVANT_POST_BUILD_PATHS
        and not path.startswith(NON_BUILD_RELEVANT_POST_BUILD_PREFIXES)
    ]
    if disallowed:
        preview = ", ".join(disallowed[:5])
        raise PackageError(
            "release commit changes build-relevant paths after the fixed-point "
            f"build: {preview}"
        )

    critical_equivalence = validate_build_critical_blob_equivalence(
        repository,
        build_commit=build_commit,
        release_commit=release_commit,
        build_receipt=build_receipt,
    )
    return {
        "status": "PASS",
        "build_commit": build_commit,
        "build_tree": build_tree,
        "release_commit": release_commit,
        "release_tree": release_tree,
        "release_descends_from_build": True,
        "intervening_changed_path_count": len(changed_paths),
        "intervening_changed_paths": changed_paths,
        "build_relevant_intervening_changes": 0,
        "build_critical_equivalence": critical_equivalence,
    }


def normalize_created_utc(value: str) -> str:
    candidate = value.strip()
    try:
        parsed = dt.datetime.fromisoformat(candidate.replace("Z", "+00:00"))
    except ValueError as exc:
        raise PackageError("--created-utc must be an ISO-8601 timestamp") from exc
    if parsed.tzinfo is None:
        raise PackageError("--created-utc must include a UTC offset")
    return (
        parsed.astimezone(dt.timezone.utc)
        .replace(microsecond=0)
        .isoformat()
        .replace("+00:00", "Z")
    )


def build_git_archive(
    repository: Path,
    commit: str,
    prefix: str,
    output: Path,
) -> None:
    if output.exists():
        raise PackageError("source archive output already exists")
    command = [
        "git",
        "-C",
        os.fspath(repository),
        "archive",
        "--format=zip",
        f"--prefix={prefix}",
        f"--output={output}",
        commit,
    ]
    try:
        completed = subprocess.run(
            command,
            check=False,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
    except OSError as exc:
        raise PackageError("git is unavailable") from exc
    if completed.returncode or not output.is_file():
        raise PackageError("git archive failed")


def projected_zip_info(
    *,
    name: str,
    source: zipfile.ZipInfo | None = None,
    directory: bool = False,
    payload_changed: bool = False,
    git_mode: str | None = None,
) -> zipfile.ZipInfo:
    date_time = source.date_time if source is not None else ZIP_TIMESTAMP
    info = zipfile.ZipInfo(name, date_time=date_time)
    info.create_system = 3
    if source is not None:
        info.create_version = source.create_version
        info.extract_version = source.extract_version
        info.reserved = source.reserved
        info.volume = source.volume
    info.compress_type = (
        source.compress_type
        if source is not None
        else (zipfile.ZIP_STORED if directory else zipfile.ZIP_DEFLATED)
    )
    if directory:
        public_mode = 0o40755
    elif git_mode is None:
        public_mode = 0o100644
    elif git_mode in {"100644", "100755", "120000"}:
        public_mode = int(git_mode, 8)
    else:
        raise PackageError("source member has an unsupported Git mode")
    info.external_attr = public_mode << 16
    info.internal_attr = source.internal_attr if source is not None else 0
    info.extra = (
        strip_zip64_extra(source.extra)
        if source is not None and payload_changed
        else (source.extra if source is not None else b"")
    )
    info.comment = source.comment if source is not None else b""
    if hasattr(info, "compress_level"):
        info.compress_level = ZIP_COMPRESSION_LEVEL
    else:  # Python 3.11 and earlier use the private storage name.
        info._compresslevel = ZIP_COMPRESSION_LEVEL
    return info


def member_contains_account_token(
    archive: zipfile.ZipFile,
    info: zipfile.ZipInfo,
    account_token: bytes,
) -> bool:
    tail = b""
    variants = account_token_variants(account_token)
    tail_length = max(max((len(item) for item in variants), default=1) - 1, 0)
    with archive.open(info, mode="r") as handle:
        for chunk in iter(lambda: handle.read(HASH_CHUNK_SIZE), b""):
            scan = tail + chunk
            if any(variant in scan.lower() for variant in variants):
                return True
            tail = scan[-tail_length:] if tail_length else b""
    return False


def build_sanitized_git_archive(
    repository: Path,
    commit: str,
    tree: str,
    prefix: str,
    output: Path,
    *,
    account_token: bytes | None,
) -> tuple[dict[str, Any], dict[str, Mapping[str, Any]], dict[str, Any]]:
    """Build a complete deterministic source projection with declared redactions."""

    if account_token is None:
        raise PackageError(
            "cannot derive a local account token for fail-closed source sanitization"
        )
    if output.exists():
        raise PackageError("source archive output already exists")
    manifest_name = f"{prefix}{SOURCE_REDACTION_MANIFEST}"
    safe_member_name(manifest_name, directory_allowed=False)
    raw_output = output.with_name(f".{output.name}.git-archive")
    if raw_output.exists():
        raise PackageError("private git-archive scratch output already exists")

    transformed: dict[str, bytes] = {}
    redactions: list[dict[str, Any]] = []
    try:
        build_git_archive(repository, commit, prefix, raw_output)
        raw_identity = file_identity(raw_output, name="private-git-archive.zip")
        raw_check = inspect_zip(raw_output, required_prefix=prefix)
        tree_modes = git_tree_modes(repository, commit)
        expected_files: dict[str, Mapping[str, Any]] = {
            str(item["name"]): item for item in raw_check["members"]
        }
        archive_modes: dict[str, str] = {}
        for item in raw_check["members"]:
            archive_name = str(item["name"])
            relative_name = archive_name[len(prefix) :]
            if not relative_name or archive_name != f"{prefix}{relative_name}":
                raise PackageError("source member is outside the declared prefix")
            mode = tree_modes.get(relative_name)
            if mode is None:
                raise PackageError("source member is absent from the bound Git tree")
            archive_modes[archive_name] = mode

        with zipfile.ZipFile(raw_output, mode="r") as source_archive:
            assert_no_local_account_bytes(
                source_archive.comment,
                public_name="source ZIP archive comment",
                account_token=account_token,
            )
            infos = source_archive.infolist()
            names = [info.filename for info in infos]
            if manifest_name.casefold() in {name.casefold() for name in names}:
                raise PackageError("source tree collides with the redaction manifest")
            for info in infos:
                for metadata_name, metadata in (
                    ("member name", info.filename.encode("utf-8")),
                    ("member comment", info.comment),
                    ("member extra field", info.extra),
                ):
                    assert_no_local_account_bytes(
                        metadata,
                        public_name=f"source ZIP {metadata_name}",
                        account_token=account_token,
                    )
                if info.is_dir() or not member_contains_account_token(
                    source_archive, info, account_token
                ):
                    continue
                original = source_archive.read(info)
                validate_redactable_source_text(
                    info,
                    original,
                    git_mode=archive_modes[info.filename],
                )
                if any(
                    variant in original.lower()
                    for variant in account_token_variants(account_token)[1:]
                ):
                    raise PackageError(
                        f"encoded account token in source member {info.filename!r} "
                        "cannot be safely redacted"
                    )
                public, count = redact_account_token(original, account_token)
                if count <= 0 or account_token_occurs(public, account_token):
                    raise PackageError("source-member account redaction failed")
                transformed[info.filename] = public
                public_identity = {
                    "name": info.filename,
                    "bytes": len(public),
                    "sha256": sha256_bytes(public),
                }
                expected_files[info.filename] = public_identity
                redactions.append(
                    {
                        "name": info.filename,
                        "occurrences": count,
                        "original_bytes": len(original),
                        "original_sha256": sha256_bytes(original),
                        "public_bytes": len(public),
                        "public_sha256": public_identity["sha256"],
                    }
                )

            redactions.sort(key=lambda item: str(item["name"]))
            projection_manifest = {
                "schema": "unofficial-ai-integrated-stacks-source-projection/v1",
                "source": {"commit": commit, "tree": tree},
                "archive_prefix": prefix,
                "policy": (
                    "Complete commit-bound git-archive projection. The live local "
                    "account token is replaced by [LOCAL_ACCOUNT_REDACTED] in strict "
                    "UTF-8 regular-file members; names, metadata, binary members, "
                    "and alternate encodings must contain zero occurrences."
                ),
                "private_git_archive": {
                    "bytes": raw_identity["bytes"],
                    "sha256": raw_identity["sha256"],
                    "entry_count": raw_check["entry_count"],
                    "file_count": raw_check["file_count"],
                    "member_tuple_set_sha256": raw_check[
                        "member_tuple_set_sha256"
                    ],
                },
                "public_projection": {
                    "added_manifest_member": manifest_name,
                    "redacted_member_count": len(redactions),
                    "replacement_count": sum(
                        int(item["occurrences"]) for item in redactions
                    ),
                    "unchanged_file_count": raw_check["file_count"]
                    - len(redactions),
                },
                "redactions": redactions,
                "checks": {
                    "source_commit_and_tree_bound": True,
                    "source_member_order_preserved": True,
                    "source_member_timestamps_preserved": True,
                    "source_member_modes_reconstructed_from_git_tree": True,
                    "member_names_changed": 0,
                    "binary_members_redacted": 0,
                    "account_token_value_recorded": False,
                    "all_changes_declared": True,
                },
            }
            manifest_data = json_bytes(projection_manifest)
            assert_no_local_path_bytes(
                manifest_data,
                public_name=SOURCE_REDACTION_MANIFEST,
                account_token=account_token,
            )
            expected_files[manifest_name] = {
                "name": manifest_name,
                "bytes": len(manifest_data),
                "sha256": sha256_bytes(manifest_data),
            }

            try:
                with zipfile.ZipFile(
                    output,
                    mode="x",
                    compression=zipfile.ZIP_DEFLATED,
                    compresslevel=ZIP_COMPRESSION_LEVEL,
                    allowZip64=True,
                    strict_timestamps=True,
                ) as public_archive:
                    public_archive.comment = source_archive.comment
                    for source_info in infos:
                        output_info = projected_zip_info(
                            name=source_info.filename,
                            source=source_info,
                            directory=source_info.is_dir(),
                            payload_changed=source_info.filename in transformed,
                            git_mode=(
                                None
                                if source_info.is_dir()
                                else archive_modes[source_info.filename]
                            ),
                        )
                        if source_info.is_dir():
                            public_archive.writestr(output_info, b"")
                            continue
                        member_data = transformed.get(source_info.filename)
                        if member_data is None:
                            member_data = source_archive.read(source_info)
                        public_archive.writestr(output_info, member_data)
                    manifest_info = projected_zip_info(
                        name=manifest_name,
                        directory=False,
                    )
                    public_archive.writestr(manifest_info, manifest_data)
            except (OSError, zipfile.BadZipFile) as exc:
                raise PackageError(
                    "could not create deterministic sanitized source ZIP"
                ) from exc

        source_check = inspect_zip(
            output,
            expected_files=expected_files,
            required_prefix=prefix,
            scan_public_text=True,
            allow_redacted_provenance_paths=True,
            account_token=account_token,
        )
        if source_check["entry_count"] != raw_check["entry_count"] + 1:
            raise PackageError("source projection has an unexpected entry count")
        with zipfile.ZipFile(raw_output, mode="r") as original_archive, zipfile.ZipFile(
            output, mode="r"
        ) as public_archive:
            if original_archive.comment != public_archive.comment:
                raise PackageError("source projection did not preserve archive metadata")
            original_infos = original_archive.infolist()
            public_infos = public_archive.infolist()
            if [item.filename for item in public_infos[:-1]] != [
                item.filename for item in original_infos
            ] or public_infos[-1].filename != manifest_name:
                raise PackageError("source projection did not preserve member order")
            for original_info, public_info in zip(original_infos, public_infos[:-1]):
                expected_extra = (
                    strip_zip64_extra(original_info.extra)
                    if original_info.filename in transformed
                    else original_info.extra
                )
                expected_mode = (
                    0o40755
                    if original_info.is_dir()
                    else int(archive_modes[original_info.filename], 8)
                )
                if (
                    public_info.create_system != 3
                    or public_info.external_attr != expected_mode << 16
                    or original_info.internal_attr != public_info.internal_attr
                    or original_info.date_time != public_info.date_time
                    or original_info.create_version != public_info.create_version
                    or original_info.extract_version != public_info.extract_version
                    or original_info.comment != public_info.comment
                    or expected_extra != public_info.extra
                ):
                    raise PackageError(
                        "source projection did not preserve declared source metadata"
                    )
        return projection_manifest, expected_files, source_check
    finally:
        try:
            raw_output.unlink(missing_ok=True)
        except OSError:
            pass


def deterministic_zip(
    output: Path,
    members: Sequence[tuple[str, Path]],
) -> None:
    if output.exists():
        raise PackageError("deterministic ZIP output already exists")
    ordered = sorted(members, key=lambda item: item[0])
    if len({name.casefold() for name, _ in ordered}) != len(ordered):
        raise PackageError("ZIP input member names are not unique")
    try:
        with zipfile.ZipFile(
            output,
            mode="x",
            compression=zipfile.ZIP_DEFLATED,
            compresslevel=ZIP_COMPRESSION_LEVEL,
            allowZip64=True,
            strict_timestamps=True,
        ) as archive:
            archive.comment = b""
            for member_name, source in ordered:
                safe_member_name(member_name, directory_allowed=False)
                info = zipfile.ZipInfo(member_name, date_time=ZIP_TIMESTAMP)
                info.create_system = 3
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o100644 << 16
                info.internal_attr = 0
                info.extra = b""
                info.comment = b""
                if hasattr(info, "compress_level"):
                    info.compress_level = ZIP_COMPRESSION_LEVEL
                else:  # Python 3.11 and earlier use the private storage name.
                    info._compresslevel = ZIP_COMPRESSION_LEVEL
                with source.open("rb") as source_handle, archive.open(
                    info, mode="w", force_zip64=True
                ) as member_handle:
                    shutil.copyfileobj(
                        source_handle,
                        member_handle,
                        length=HASH_CHUNK_SIZE,
                    )
    except (OSError, zipfile.BadZipFile) as exc:
        raise PackageError("could not create deterministic ZIP") from exc


def inspect_zip(
    path: Path,
    *,
    expected_files: Mapping[str, Mapping[str, Any]] | None = None,
    required_prefix: str | None = None,
    scan_public_text: bool = False,
    allow_redacted_provenance_paths: bool = False,
    account_token: bytes | None = None,
) -> dict[str, Any]:
    members: list[dict[str, Any]] = []
    try:
        with zipfile.ZipFile(path, mode="r") as archive:
            if scan_public_text:
                assert_no_local_account_bytes(
                    archive.comment,
                    public_name=f"archive {path.name!r} comment",
                    account_token=account_token,
                )
            infos = archive.infolist()
            names = [info.filename for info in infos]
            if len(names) != len(set(names)) or len(names) != len(
                {name.casefold() for name in names}
            ):
                raise PackageError(f"archive {path.name!r} has duplicate members")
            for info in infos:
                safe_member_name(info.filename, directory_allowed=True)
                if scan_public_text:
                    for metadata_name, metadata in (
                        ("member name", info.filename.encode("utf-8")),
                        ("member comment", info.comment),
                        ("member extra field", info.extra),
                    ):
                        assert_no_local_account_bytes(
                            metadata,
                            public_name=f"archive {metadata_name}",
                            account_token=account_token,
                        )
                    if not allow_redacted_provenance_paths:
                        assert_no_local_path_bytes(
                            info.filename.encode("utf-8"),
                            public_name="archive member name",
                            account_token=None,
                        )
                if required_prefix is not None and not info.filename.startswith(
                    required_prefix
                ):
                    raise PackageError(
                        f"archive {path.name!r} has a member outside its prefix"
                    )
                if info.flag_bits & 0x1:
                    raise PackageError(f"archive {path.name!r} has an encrypted member")
                if info.is_dir():
                    continue
                digest = hashlib.sha256()
                account_tail = b""
                path_tail = b""
                token_variants = account_token_variants(account_token)
                account_tail_length = max(
                    max((len(item) for item in token_variants), default=1) - 1,
                    0,
                )
                with archive.open(info, mode="r") as handle:
                    for chunk in iter(lambda: handle.read(HASH_CHUNK_SIZE), b""):
                        digest.update(chunk)
                        if scan_public_text:
                            account_scan = account_tail + chunk
                            assert_no_local_account_bytes(
                                account_scan,
                                public_name=info.filename,
                                account_token=account_token,
                            )
                            account_tail = (
                                account_scan[-account_tail_length:]
                                if account_tail_length
                                else b""
                            )
                            if (
                                is_public_text_member(info.filename)
                                and not allow_redacted_provenance_paths
                            ):
                                path_scan = path_tail + chunk
                                assert_no_local_path_bytes(
                                    path_scan,
                                    public_name=info.filename,
                                    account_token=None,
                                )
                                path_tail = path_scan[-512:]
                members.append(
                    {
                        "name": info.filename,
                        "bytes": info.file_size,
                        "sha256": digest.hexdigest().upper(),
                    }
                )
    except PackageError:
        raise
    except (OSError, EOFError, RuntimeError, zipfile.BadZipFile) as exc:
        raise PackageError(f"archive {path.name!r} failed reopen validation") from exc

    actual = {str(item["name"]): item for item in members}
    if expected_files is not None:
        if set(actual) != set(expected_files):
            raise PackageError(f"archive {path.name!r} has the wrong member listing")
        for name, expected in expected_files.items():
            observed = actual[name]
            if (
                int(observed["bytes"]) != int(expected["bytes"])
                or str(observed["sha256"]).upper()
                != str(expected["sha256"]).upper()
            ):
                raise PackageError(
                    f"archive {path.name!r} member {name!r} failed identity validation"
                )
    ordered = sorted(members, key=lambda item: str(item["name"]))
    return {
        "entry_count": len(infos),
        "file_count": len(ordered),
        "member_tuple_set_sha256": canonical_member_digest(ordered),
        "members": ordered,
    }


def load_json_receipt(
    path: Path,
    *,
    role: str,
    account_token: bytes | None,
) -> tuple[bytes, dict[str, Any]]:
    if not path.is_file():
        raise PackageError(f"{role} is missing")
    try:
        raw = path.read_bytes()
    except OSError as exc:
        raise PackageError(f"{role} is unreadable") from exc
    assert_no_local_path_bytes(
        raw,
        public_name=path.name,
        account_token=account_token,
    )
    try:
        value = json.loads(raw)
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise PackageError(f"{role} is not valid UTF-8 JSON") from exc
    if not isinstance(value, dict):
        raise PackageError(f"{role} must contain a JSON object")
    return raw, value


def validate_build_artifacts(
    build_receipt: Mapping[str, Any],
    build_output_root: Path,
) -> list[dict[str, Any]]:
    if build_receipt.get("status") != "PASS":
        raise PackageError("build receipt status is not PASS")

    build = build_receipt.get("build")
    if not isinstance(build, Mapping):
        raise PackageError("build receipt is missing its build profile")
    raw_stems = build.get("stems")
    if not isinstance(raw_stems, list) or not raw_stems:
        raise PackageError("build receipt must bind a nonempty ordered stem profile")
    expected_stems: list[str] = []
    expected_stems_casefold: set[str] = set()
    for stem in raw_stems:
        if (
            not isinstance(stem, str)
            or not SAFE_LABEL_RE.fullmatch(stem)
            or stem in {".", ".."}
            or stem.casefold() in expected_stems_casefold
        ):
            raise PackageError("build receipt has an invalid or duplicate profile stem")
        expected_stems.append(stem)
        expected_stems_casefold.add(stem.casefold())
    expected_pdf_count = len(expected_stems)

    raw_artifacts = build_receipt.get("artifacts")
    if not isinstance(raw_artifacts, list) or len(raw_artifacts) != expected_pdf_count:
        raise PackageError(
            "build receipt artifact count does not match its ordered stem profile"
        )
    if not build_output_root.is_dir():
        raise PackageError("build-output root is missing")

    observed: list[dict[str, Any]] = []
    seen_stems: set[str] = set()
    for raw in raw_artifacts:
        if not isinstance(raw, dict):
            raise PackageError("build receipt has a malformed artifact entry")
        stem = raw.get("stem")
        expected_bytes = raw.get("bytes")
        expected_sha = raw.get("sha256")
        pages = raw.get("pages")
        if (
            not isinstance(stem, str)
            or not SAFE_LABEL_RE.fullmatch(stem)
            or stem in {".", ".."}
            or stem.casefold() in seen_stems
        ):
            raise PackageError("build receipt has an invalid or duplicate PDF stem")
        seen_stems.add(stem.casefold())
        if not isinstance(expected_bytes, int) or expected_bytes <= 0:
            raise PackageError(f"PDF artifact {stem!r} has an invalid byte count")
        if not isinstance(expected_sha, str) or not re.fullmatch(
            r"[0-9A-Fa-f]{64}", expected_sha
        ):
            raise PackageError(f"PDF artifact {stem!r} has an invalid SHA-256")
        if not isinstance(pages, int) or pages <= 0:
            raise PackageError(f"PDF artifact {stem!r} has an invalid page count")
        pdf = build_output_root / f"{stem}.pdf"
        if not pdf.is_file():
            raise PackageError(f"expected PDF {stem + '.pdf'!r} is missing")
        try:
            with pdf.open("rb") as handle:
                magic = handle.read(5)
            actual_bytes = pdf.stat().st_size
        except OSError as exc:
            raise PackageError(f"expected PDF {stem + '.pdf'!r} is unreadable") from exc
        if magic != b"%PDF-":
            raise PackageError(f"artifact {stem + '.pdf'!r} is not a PDF")
        actual_sha = sha256_file(pdf)
        if actual_bytes != expected_bytes or actual_sha != expected_sha.upper():
            raise PackageError(f"PDF artifact {stem + '.pdf'!r} does not match its receipt")
        observed.append(
            {
                "name": f"{stem}.pdf",
                "stem": stem,
                "pages": pages,
                "bytes": actual_bytes,
                "sha256": actual_sha,
                "source": pdf,
            }
        )

    observed_stems = [str(item["stem"]) for item in observed]
    if observed_stems != expected_stems:
        raise PackageError(
            "build receipt artifacts do not match its ordered stem profile"
        )

    direct_pdfs = {
        item.name.casefold()
        for item in build_output_root.glob("*.pdf")
        if item.is_file()
    }
    expected_names = {str(item["name"]).casefold() for item in observed}
    if direct_pdfs != expected_names:
        raise PackageError(
            "build-output root PDF listing does not exactly match the build receipt"
        )

    chapter_count = build.get("chapter_count")
    if chapter_count != expected_pdf_count:
        raise PackageError("build receipt chapter count is inconsistent")
    tuple_lines = [
        "|".join(
            (
                str(item["stem"]),
                str(item["pages"]),
                str(item["bytes"]),
                str(item["sha256"]),
            )
        )
        for item in sorted(observed, key=lambda value: str(value["stem"]))
    ]
    tuple_digest = sha256_bytes(
        (("\n".join(tuple_lines)) + "\n").encode("utf-8")
    )
    recorded_digest = build.get("artifact_tuple_set_sha256")
    if recorded_digest is not None and str(recorded_digest).upper() != tuple_digest:
        raise PackageError("build receipt artifact tuple digest is inconsistent")
    return sorted(observed, key=lambda item: str(item["name"]))


def receipt_members(
    build_receipt_path: Path,
    validation_receipt_paths: Sequence[Path],
    *,
    account_token: bytes | None,
) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    paths = [build_receipt_path, *validation_receipt_paths]
    unique_paths: list[Path] = []
    resolved_seen: set[str] = set()
    for path in paths:
        try:
            resolved = os.path.normcase(os.fspath(path.resolve(strict=False)))
        except OSError as exc:
            raise PackageError("validation receipt path cannot be resolved") from exc
        if resolved in resolved_seen:
            continue
        resolved_seen.add(resolved)
        unique_paths.append(path)

    basename_seen: set[str] = set()
    loaded: list[dict[str, Any]] = []
    build_value: dict[str, Any] | None = None
    for index, path in enumerate(unique_paths):
        name = path.name
        safe_member_name(name, directory_allowed=False)
        if not name.lower().endswith(".json"):
            raise PackageError("validation receipts must use .json filenames")
        if name.casefold() in basename_seen:
            raise PackageError("validation receipt basenames must be unique")
        basename_seen.add(name.casefold())
        raw, value = load_json_receipt(
            path,
            role="build receipt" if index == 0 else "validation receipt",
            account_token=account_token,
        )
        identity = {
            "name": name,
            "bytes": len(raw),
            "sha256": sha256_bytes(raw),
            "source": path,
        }
        loaded.append(identity)
        if index == 0:
            build_value = value
    if build_value is None:
        raise PackageError("build receipt is required")
    return build_value, sorted(loaded, key=lambda item: str(item["name"]))


def build_readme(
    *,
    profile: str,
    display_label: str,
    commit: str,
    tree: str,
    source_name: str,
    pdf_name: str,
    validation_name: str,
    artifacts: Sequence[Mapping[str, Any]],
    receipt_names: Sequence[str],
    official_baseline: str | None,
    source_redacted_members: int,
    source_redaction_count: int,
    semantic_scope: Mapping[str, Any] | None = None,
) -> bytes:
    pages = sum(int(item["pages"]) for item in artifacts)
    pdf_bytes = sum(int(item["bytes"]) for item in artifacts)
    baseline_text = (
        f"The official Stacks baseline recorded by the build is commit\n"
        f"`{official_baseline}`. "
        if official_baseline
        else "The source archive records the exact official Stacks baseline. "
    )
    receipts = ", ".join(f"`{name}`" for name in receipt_names)
    if profile == EGA_SOURCE_PROFILE:
        if not isinstance(semantic_scope, Mapping):
            raise PackageError("EGA source README lacks checkpoint scope")
        closed_scope = semantic_scope.get("closed")
        continuation = semantic_scope.get("continuation")
        label = semantic_scope.get("label")
        official_tag = semantic_scope.get("official_tag")
        if not all(
            isinstance(value, str) and value
            for value in (closed_scope, continuation, label, official_tag)
        ):
            raise PackageError("EGA source README has invalid checkpoint scope")
        heading = f"{PROJECT_TITLE} — {closed_scope} source checkpoint"
        opening = (
            f"This preservation release captures the validated {closed_scope} "
            "source-integration checkpoint and its fresh post-proof fixed-point\n"
            f"build from [{PROJECT_TITLE}]({PROJECT_URL}) at release commit "
            f"`{commit}` (tree `{tree}`)."
        )
        profile_validation = (
            "- the exact base-to-content Git diff, the single hash-bound "
            f"`{label}` proof replacement (official Stacks tag `{official_tag}`), "
            "and every dossier/receipt blob matched the source checkpoint\n"
            "- the mathematical content was byte-identical at build and release, "
            "and no registry, tag, composition, root-PDF, undeclared root-TeX, "
            "or post-build TeX mutation was admitted"
        )
        scope_note = (
            f"The {closed_scope} source slice is integrated and validated. The EGA "
            f"integration program remains incomplete and continues at {continuation}. "
            "This release does not claim complete EGA integration or machine-formal "
            "verification."
        )
    elif profile == EGA_SEMANTIC_PROFILE:
        if not isinstance(semantic_scope, Mapping):
            raise PackageError("EGA semantic README lacks checkpoint scope")
        closed_scope = semantic_scope.get("closed")
        continuation = semantic_scope.get("continuation")
        if not isinstance(closed_scope, str) or not isinstance(continuation, str):
            raise PackageError("EGA semantic README has invalid checkpoint scope")
        heading = f"{PROJECT_TITLE} — {closed_scope} semantic checkpoint"
        opening = (
            f"This preservation release captures the validated {closed_scope} "
            "semantic-integration checkpoint of the\n"
            f"[{PROJECT_TITLE}]({PROJECT_URL}) at source commit `{commit}` "
            f"(tree `{tree}`)."
        )
        profile_validation = (
            "- the receipt-declared semantic changed-path inventory matched "
            "the exact Git diff and every byte/SHA-256/Git-blob identity\n"
            "- no root-level TeX/PDF, registry, lease, or composition state "
            "changed"
        )
        scope_note = (
            f"The {closed_scope} semantic integration slice is closed. The EGA "
            "integration program remains incomplete and continues at "
            f"{continuation}. This release does not claim complete EGA integration or "
            "machine-formal verification."
        )
    else:
        heading = f"{PROJECT_TITLE} — {display_label} validated checkpoint"
        opening = (
            f"This preservation release captures the validated {display_label} "
            "fixed point of the\n"
            f"[{PROJECT_TITLE}]({PROJECT_URL}) at source commit `{commit}` "
            f"(tree `{tree}`)."
        )
        profile_validation = ""
        scope_note = (
            "The EGA integration program remains incomplete; its exact live "
            "continuation cursor is recorded in the repository's EGA dossier. "
            "This release does not claim complete EGA integration or "
            "machine-formal verification."
        )
    text = f"""# {heading}

{opening}

The project is an unofficial, AI-written integration built on the original
Stacks Project. It does not claim upstream endorsement, affiliation, review,
approval, or official Stacks tags for local additions.

## Validation

- {len(artifacts)} fixed-point chapter PDFs
- {pages:,} total pages
- {pdf_bytes:,} total PDF bytes
- every PDF byte count and SHA-256 matched the build receipt
- every ZIP was reopened and its complete listing and member hashes validated
- validation receipts preserved: {receipts}
{profile_validation}

{scope_note}

## Files

- `{source_name}` — deterministic complete source projection of the bound Git
  commit; {source_redaction_count} live-account-token occurrence(s) in
  {source_redacted_members} strict-UTF-8 provenance member(s) were replaced,
  all changes are hash-bound in the embedded `{SOURCE_REDACTION_MANIFEST}`, and
  every unchanged source member remains byte-identical to `git archive`
- `{pdf_name}` — the {len(artifacts)} validated chapter PDFs in the exact
  ordered profile bound by the fixed-point build receipt
- `{validation_name}` — the supplied build and validation receipts
- `RELEASE.json` — machine-readable release and archive identities
- `SHA256SUMS.txt` — SHA-256 inventory for the other five release assets

## Provenance and license

{baseline_text}The integrated project and this preservation
release are distributed under GNU Free Documentation License 1.2 only; see
`COPYING` in the source archive. The historical-source Verdier contribution is
independently worded and claims neither an official Stacks tag nor upstream
endorsement.

Permanent preservation uses the existing Zenodo concept DOI
[{ZENODO_CONCEPT_DOI}](https://doi.org/{ZENODO_CONCEPT_DOI}).
"""
    return text.encode("utf-8")


def safe_mapping_value(mapping: Mapping[str, Any], *keys: str) -> Any:
    value: Any = mapping
    for key in keys:
        if not isinstance(value, Mapping):
            return None
        value = value.get(key)
    return value


def public_pdf_member(item: Mapping[str, Any]) -> dict[str, Any]:
    return {
        "name": str(item["name"]),
        "pages": int(item["pages"]),
        "bytes": int(item["bytes"]),
        "sha256": str(item["sha256"]),
    }


def public_file_member(item: Mapping[str, Any]) -> dict[str, Any]:
    return {
        "name": str(item["name"]),
        "bytes": int(item["bytes"]),
        "sha256": str(item["sha256"]),
    }


def prepare_release(
    *,
    profile: str,
    label: str,
    display_label: str,
    release_id: str,
    created_utc: str,
    commit: str,
    tree: str,
    source_binding: Mapping[str, Any],
    build_receipt: Mapping[str, Any],
    build_receipt_identity: Mapping[str, Any],
    artifacts: Sequence[Mapping[str, Any]],
    receipt_identities: Sequence[Mapping[str, Any]],
    source_zip_identity: Mapping[str, Any],
    pdf_zip_identity: Mapping[str, Any],
    validation_zip_identity: Mapping[str, Any],
    readme_identity: Mapping[str, Any],
    source_check: Mapping[str, Any],
    source_projection: Mapping[str, Any],
    pdf_check: Mapping[str, Any],
    validation_check: Mapping[str, Any],
) -> dict[str, Any]:
    composition = build_receipt.get("composition")
    if not isinstance(composition, Mapping):
        composition = {}
    build = build_receipt.get("build")
    if not isinstance(build, Mapping):
        build = {}
    official_baseline = composition.get("authority_commit")
    integration: dict[str, Any] = {
        "overlay_or_version_label": label,
        "last_composed_errata": composition.get("last_admitted_overlay"),
        "registry_cutoff": composition.get("registry_cutoff_commit"),
        "registered_overlays": composition.get("registered_overlays"),
        "registered_stable_ids": composition.get("registered_stable_ids"),
        "affected_source_stems": composition.get("affected_source_stems"),
    }
    integration = {key: value for key, value in integration.items() if value is not None}
    checkpoint: Mapping[str, Any] | None = None
    if profile == EGA_SOURCE_PROFILE:
        checkpoint = source_binding.get("ega_source_checkpoint")
        if not isinstance(checkpoint, Mapping):
            raise PackageError("EGA source binding lacks checkpoint evidence")
        integration["profile"] = EGA_SOURCE_PROFILE
        integration["ega_source_checkpoint"] = {
            "schema": checkpoint.get("schema"),
            "base_commit": checkpoint.get("base_commit"),
            "content_commit": checkpoint.get("content_commit"),
            "build_commit": checkpoint.get("build_commit"),
            "release_commit": checkpoint.get("release_commit"),
            "source_unit": checkpoint.get("source_unit"),
            "root_change": checkpoint.get("root_change"),
            "changed_path_count": checkpoint.get("changed_path_count"),
            "changed_paths_tuple_sha256": checkpoint.get(
                "changed_paths_tuple_sha256"
            ),
            "git_diff_exact": checkpoint.get("git_diff_exact"),
            "source_drift": checkpoint.get("source_drift"),
        }
    elif profile == EGA_SEMANTIC_PROFILE:
        checkpoint = source_binding.get("ega_semantic_checkpoint")
        if not isinstance(checkpoint, Mapping):
            raise PackageError("EGA semantic source binding lacks checkpoint evidence")
        integration["profile"] = EGA_SEMANTIC_PROFILE
        integration["ega_semantic_checkpoint"] = {
            "schema": checkpoint.get("schema"),
            "base_commit": checkpoint.get("base_commit"),
            "content_commit": checkpoint.get("content_commit"),
            "release_commit": checkpoint.get("release_commit"),
            "scope": checkpoint.get("scope"),
            "changed_path_count": checkpoint.get("changed_path_count"),
            "git_diff_exact": checkpoint.get("git_diff_exact"),
        }
    pages = sum(int(item["pages"]) for item in artifacts)
    pdf_bytes = sum(int(item["bytes"]) for item in artifacts)
    if profile == EGA_SOURCE_PROFILE:
        schema = "unofficial-stacks-project-ai-drafts-ega-source-preservation-package/v1"
        checkpoint_unit = checkpoint.get("source_unit") if checkpoint else None
        if not isinstance(checkpoint_unit, Mapping):
            raise PackageError("EGA source package lacks checkpoint scope")
        closed_scope = checkpoint_unit.get("name")
        continuation = checkpoint_unit.get("next_source_unit")
        if not isinstance(closed_scope, str) or not isinstance(continuation, str):
            raise PackageError("EGA source package has invalid checkpoint scope")
        title = f"{PROJECT_TITLE} — {closed_scope} source checkpoint"
        scope_note = (
            f"{closed_scope} source integration and its fresh fixed-point build "
            f"are validated; the incomplete EGA integration program continues at "
            f"{continuation}. Complete EGA integration and formal verification are "
            "not claimed."
        )
    elif profile == EGA_SEMANTIC_PROFILE:
        schema = (
            "unofficial-ai-integrated-stacks-ega-semantic-preservation-package/v1"
        )
        checkpoint_scope = checkpoint.get("scope")
        if not isinstance(checkpoint_scope, Mapping):
            raise PackageError("EGA semantic package lacks checkpoint scope")
        closed_scope = checkpoint_scope.get("closed")
        continuation = checkpoint_scope.get("continuation")
        if not isinstance(closed_scope, str) or not isinstance(continuation, str):
            raise PackageError("EGA semantic package has invalid checkpoint scope")
        title = f"{PROJECT_TITLE} — {closed_scope} semantic checkpoint"
        scope_note = (
            f"{closed_scope} semantic integration is closed; the incomplete EGA "
            f"integration program continues at {continuation}. Complete EGA "
            "integration and formal verification are not claimed."
        )
    else:
        schema = "unofficial-ai-integrated-stacks-preservation-package/v2"
        title = f"{PROJECT_TITLE} — validated {display_label} checkpoint"
        scope_note = (
            "EGA integration remains partial; its exact live continuation cursor "
            "is recorded in the repository's EGA dossier. Complete EGA "
            "integration and formal verification are not claimed."
        )
    return {
        "schema": schema,
        "release": release_id,
        "created_utc": created_utc,
        "title": title,
        "source": {
            "repository": PROJECT_URL,
            "commit": commit,
            "tree": tree,
            **(
                {"official_stacks_baseline": official_baseline}
                if isinstance(official_baseline, str)
                else {}
            ),
            "license": LICENSE_ID,
        },
        "integration": integration,
        "validation": {
            "status": "PASS",
            "build_chapters": len(artifacts),
            "pages": pages,
            "pdf_bytes": pdf_bytes,
            "fixed_point_sweep": build.get("global_fixed_point_sweep"),
            "artifact_tuple_set_sha256": build.get(
                "artifact_tuple_set_sha256"
            ),
            "release_source_binding": dict(source_binding),
            "build_receipt": public_file_member(build_receipt_identity),
            "receipts": [public_file_member(item) for item in receipt_identities],
        },
        "archives": {
            "source": {
                "name": source_zip_identity["name"],
                "entry_count": source_check["entry_count"],
                "file_count": source_check["file_count"],
                "member_tuple_set_sha256": source_check[
                    "member_tuple_set_sha256"
                ],
                "reopen_and_listing": "PASS",
                "local_account_name_scan": "PASS",
                "provenance_path_policy": (
                    "complete commit-bound privacy-sanitized Git projection; "
                    "already-redacted path-shaped provenance strings may remain"
                ),
                "privacy_redaction_manifest": source_projection[
                    "public_projection"
                ]["added_manifest_member"],
                "redacted_member_count": source_projection["public_projection"][
                    "redacted_member_count"
                ],
                "replacement_count": source_projection["public_projection"][
                    "replacement_count"
                ],
                "private_git_archive_member_tuple_set_sha256": source_projection[
                    "private_git_archive"
                ]["member_tuple_set_sha256"],
                "unchanged_source_members_byte_identical": True,
            },
            "pdfs": {
                "name": pdf_zip_identity["name"],
                "member_count": pdf_check["file_count"],
                "member_tuple_set_sha256": pdf_check[
                    "member_tuple_set_sha256"
                ],
                "members": [public_pdf_member(item) for item in artifacts],
                "reopen_listing_and_member_hashes": "PASS",
            },
            "validation": {
                "name": validation_zip_identity["name"],
                "member_count": validation_check["file_count"],
                "member_tuple_set_sha256": validation_check[
                    "member_tuple_set_sha256"
                ],
                "members": [public_file_member(item) for item in receipt_identities],
                "reopen_listing_and_member_hashes": "PASS",
            },
        },
        "preservation": {
            "zenodo_concept_doi": ZENODO_CONCEPT_DOI,
            "license": LICENSE_ID,
            "nonendorsement": (
                "Unofficial independent work; no Stacks Project affiliation, "
                "review, approval, or endorsement is claimed."
            ),
        },
        "assets": [
            public_file_member(readme_identity),
            public_file_member(source_zip_identity),
            public_file_member(pdf_zip_identity),
            public_file_member(validation_zip_identity),
        ],
        "scope_note": scope_note,
    }


def write_new(path: Path, data: bytes, *, role: str) -> None:
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as handle:
            handle.write(data)
    except FileExistsError as exc:
        raise PackageError(f"{role} already exists") from exc
    except OSError as exc:
        raise PackageError(f"could not write {role}") from exc


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--profile",
        choices=(ERRATA_PROFILE, EGA_SEMANTIC_PROFILE, EGA_SOURCE_PROFILE),
        default=ERRATA_PROFILE,
        help=(
            "package policy profile (default: errata); ega-semantic requires "
            "a semantic-only checkpoint; ega-source requires an exact "
            "source-changing checkpoint and a checkpoint-bound fresh build"
        ),
    )
    parser.add_argument(
        "--checkpoint-receipt",
        type=Path,
        help=(
            "EGA semantic or source checkpoint JSON binding base/content "
            "commits, scope, and exact changed-path blob identities"
        ),
    )
    parser.add_argument(
        "--source-commit",
        required=True,
        help="Git commit (full or unambiguous hexadecimal prefix) to archive",
    )
    parser.add_argument(
        "--version-label",
        "--label",
        "--overlay-label",
        dest="version_label",
        required=True,
        help="safe release/overlay label used in public names (for example r26)",
    )
    parser.add_argument(
        "--build-receipt",
        type=Path,
        required=True,
        help=(
            "fixed-point build receipt binding the exact ordered PDF stem "
            "profile and artifact identities"
        ),
    )
    parser.add_argument(
        "--validation-receipt",
        dest="validation_receipts",
        action="append",
        type=Path,
        default=[],
        help="additional JSON receipt to preserve; repeat for each receipt",
    )
    parser.add_argument(
        "--validation-receipts",
        dest="validation_receipts",
        action="extend",
        nargs="+",
        type=Path,
        help="one or more additional JSON receipts to preserve",
    )
    parser.add_argument(
        "--build-output-root",
        type=Path,
        required=True,
        help=(
            "directory whose top level contains exactly the ordered PDF "
            "profile bound by the build receipt"
        ),
    )
    parser.add_argument(
        "--staging-dir",
        type=Path,
        required=True,
        help="new or empty directory that will receive the six release assets",
    )
    parser.add_argument(
        "--package-receipt",
        "--receipt",
        type=Path,
        help=(
            "sanitized package-build receipt path; defaults beside the staging "
            "directory"
        ),
    )
    parser.add_argument(
        "--receipt-in-staging",
        action="store_true",
        help=(
            "write PACKAGE_RECEIPT.json inside staging as non-release "
            "administrative evidence"
        ),
    )
    parser.add_argument(
        "--repository",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="Git repository to archive (default: repository containing this tool)",
    )
    parser.add_argument(
        "--created-utc",
        help=(
            "deterministic ISO-8601 release time; defaults to the source commit "
            "time"
        ),
    )
    args = parser.parse_args(argv)
    if args.receipt_in_staging and args.package_receipt is not None:
        parser.error("--receipt-in-staging and --package-receipt are mutually exclusive")
    if args.profile in {EGA_SEMANTIC_PROFILE, EGA_SOURCE_PROFILE} and (
        args.checkpoint_receipt is None
    ):
        parser.error(f"--profile {args.profile} requires --checkpoint-receipt")
    if args.profile == ERRATA_PROFILE and args.checkpoint_receipt is not None:
        parser.error(
            "--checkpoint-receipt is only valid with an EGA checkpoint profile"
        )
    return args


def is_within(candidate: Path, parent: Path) -> bool:
    try:
        candidate.resolve(strict=False).relative_to(parent.resolve(strict=False))
    except (OSError, ValueError):
        return False
    return True


def verify_checksum_inventory(
    data: bytes,
    expected: Sequence[Mapping[str, Any]],
) -> None:
    expected_lines = [
        f"{item['sha256']}  {item['name']}"
        for item in sorted(expected, key=lambda value: str(value["name"]))
    ]
    try:
        actual_lines = data.decode("ascii").splitlines()
    except UnicodeDecodeError as exc:
        raise PackageError("SHA256SUMS.txt is not ASCII") from exc
    if actual_lines != expected_lines:
        raise PackageError("SHA256SUMS.txt failed inventory validation")


def run(args: argparse.Namespace) -> dict[str, Any]:
    profile = args.profile
    label = args.version_label
    if not SAFE_LABEL_RE.fullmatch(label) or label in {".", ".."}:
        raise PackageError("version label contains unsafe characters")
    display_label = label.upper() if re.fullmatch(r"r\d+", label, re.I) else label
    repository = args.repository.resolve(strict=False)
    staging = args.staging_dir.resolve(strict=False)
    if staging == staging.parent:
        raise PackageError("staging directory cannot be a filesystem root")
    if staging.exists():
        if not staging.is_dir():
            raise PackageError("staging destination is not a directory")
        try:
            if any(staging.iterdir()):
                raise PackageError("staging directory must be empty")
        except OSError as exc:
            raise PackageError("staging directory is not readable") from exc

    if args.receipt_in_staging:
        receipt_path = staging / "PACKAGE_RECEIPT.json"
    elif args.package_receipt is not None:
        receipt_path = args.package_receipt.resolve(strict=False)
    else:
        receipt_path = staging.with_name(f"{staging.name}-package-receipt.json")
    receipt_inside_staging = is_within(receipt_path, staging)
    if receipt_inside_staging and receipt_path.parent != staging:
        raise PackageError("an in-staging package receipt must be a direct child")
    if receipt_path.exists():
        raise PackageError("package receipt destination already exists")

    account_token = local_account_token()
    commit, tree, commit_time = resolve_commit(repository, args.source_commit)
    created_utc = (
        normalize_created_utc(args.created_utc)
        if args.created_utc is not None
        else commit_time
    )
    release_id = f"{display_label}-{created_utc[:10]}"

    checkpoint_receipt: dict[str, Any] | None = None
    checkpoint_receipt_identity: dict[str, Any] | None = None
    checkpoint_raw: bytes | None = None
    validation_receipt_paths = list(args.validation_receipts or [])
    source_archive_inputs: dict[str, str] = {}
    checkpoint_input_path = args.checkpoint_receipt
    if profile == EGA_SOURCE_PROFILE:
        checked_paths: list[Path] = []
        for index, requested in enumerate(validation_receipt_paths, start=1):
            resolved, logical = repository_receipt_input(
                repository,
                requested,
                role=f"EGA source validation receipt {index}",
            )
            checked_paths.append(resolved)
            source_archive_inputs[
                os.path.normcase(os.fspath(resolved))
            ] = logical
        checkpoint_input_path, checkpoint_logical = repository_receipt_input(
            repository,
            args.checkpoint_receipt,
            role="EGA source checkpoint receipt",
        )
        if checkpoint_logical != EGA_SOURCE_CHECKPOINT_PATH:
            raise PackageError("EGA source checkpoint receipt path is not exact")
        source_archive_inputs[
            os.path.normcase(os.fspath(checkpoint_input_path))
        ] = checkpoint_logical
        validation_receipt_paths = checked_paths
    if profile in {EGA_SEMANTIC_PROFILE, EGA_SOURCE_PROFILE}:
        checkpoint_raw, checkpoint_receipt = load_json_receipt(
            checkpoint_input_path,
            role=f"{profile} checkpoint receipt",
            account_token=account_token,
        )
        validation_receipt_paths.append(checkpoint_input_path)
    build_receipt, receipt_inputs = receipt_members(
        args.build_receipt,
        validation_receipt_paths,
        account_token=account_token,
    )
    artifacts = validate_build_artifacts(
        build_receipt,
        args.build_output_root,
    )
    if profile == EGA_SOURCE_PROFILE:
        checkpoint_logical = EGA_SOURCE_CHECKPOINT_PATH
        build_source = build_receipt.get("source")
        if not isinstance(build_source, Mapping):
            raise PackageError("EGA source build receipt lacks its source commit")
        requested_build_commit = build_source.get("commit")
        if not isinstance(requested_build_commit, str):
            raise PackageError("EGA source build receipt has an invalid source commit")
        build_commit, _build_tree, _ = resolve_commit(
            repository, requested_build_commit
        )
        checkpoint_git_identity = git_blob_identity(
            repository, build_commit, checkpoint_logical
        )
        if (
            checkpoint_raw is None
            or checkpoint_git_identity["bytes"] != len(checkpoint_raw)
            or checkpoint_git_identity["sha256"] != sha256_bytes(checkpoint_raw)
        ):
            raise PackageError(
                "EGA source checkpoint local bytes differ from the bound build commit"
            )
        checkpoint_receipt_identity = checkpoint_git_identity
        for item in receipt_inputs:
            source_path = item["source"].resolve(strict=True)
            logical = source_archive_inputs.get(
                os.path.normcase(os.fspath(source_path))
            )
            if logical is None:
                continue
            safe_member_name(logical, directory_allowed=False)
            pure_logical = PurePosixPath(logical)
            if (
                len(pure_logical.parts) != 2
                or pure_logical.parts[0] != "validation"
                or re.fullmatch(
                    r"(?:ega-i-6\.6\.4|stacks-ega-i-6\.6\.4|"
                    r"unofficial-stacks-project-ai-drafts-ega-i-6\.6\.4)"
                    r"[A-Za-z0-9._-]*\.json",
                    pure_logical.name,
                )
                is None
            ):
                raise PackageError(
                    "EGA source validation receipt is outside its source-unit fence: "
                    + logical
                )
            try:
                observed = git_blob_identity(repository, commit, logical)
            except PackageError as exc:
                raise PackageError(
                    f"EGA source validation receipt is not committed at release: {logical}"
                ) from exc
            if (
                observed["bytes"] != item["bytes"]
                or observed["sha256"] != item["sha256"]
            ):
                raise PackageError(
                    f"EGA source validation receipt differs from release Git blob: {logical}"
                )
    source_binding = validate_release_source_binding(
        repository,
        release_commit=commit,
        release_tree=tree,
        build_receipt=build_receipt,
        profile=profile,
        checkpoint_receipt=checkpoint_receipt,
        checkpoint_receipt_identity=checkpoint_receipt_identity,
    )
    semantic_scope_value: Mapping[str, Any] | None = None
    if profile == EGA_SEMANTIC_PROFILE:
        semantic_checkpoint = source_binding.get("ega_semantic_checkpoint")
        if not isinstance(semantic_checkpoint, Mapping):
            raise PackageError("EGA semantic source binding lacks checkpoint")
        semantic_scope_value = semantic_checkpoint.get("scope")
        if not isinstance(semantic_scope_value, Mapping):
            raise PackageError("EGA semantic source binding lacks scope")
    elif profile == EGA_SOURCE_PROFILE:
        source_checkpoint = source_binding.get("ega_source_checkpoint")
        if not isinstance(source_checkpoint, Mapping):
            raise PackageError("EGA source binding lacks its checkpoint")
        source_unit = source_checkpoint.get("source_unit")
        if not isinstance(source_unit, Mapping):
            raise PackageError("EGA source binding lacks its source-unit scope")
        semantic_scope_value = {
            "closed": source_unit.get("name"),
            "continuation": source_unit.get("next_source_unit"),
            "label": source_unit.get("label"),
            "official_tag": source_unit.get("official_tag"),
        }
    build_receipt_identity = next(
        item
        for item in receipt_inputs
        if item["source"].resolve(strict=False)
        == args.build_receipt.resolve(strict=False)
    )

    short_commit = commit[:8]
    source_name = f"{PROJECT_SLUG}-{label}-source-{short_commit}.zip"
    pdf_name = f"{PROJECT_SLUG}-{label}-pdfs.zip"
    validation_name = f"{PROJECT_SLUG}-{label}-validation.zip"
    release_asset_names = {
        "README.md",
        "RELEASE.json",
        "SHA256SUMS.txt",
        source_name,
        pdf_name,
        validation_name,
    }
    if len({name.casefold() for name in release_asset_names}) != 6:
        raise PackageError("release asset names collide")
    if receipt_inside_staging and receipt_path.name.casefold() in {
        name.casefold() for name in release_asset_names
    }:
        raise PackageError("package receipt name collides with a release asset")

    staging.parent.mkdir(parents=True, exist_ok=True)
    temporary = Path(
        tempfile.mkdtemp(prefix=".errata-package-", dir=staging.parent)
    )
    moved: list[Path] = []
    staging_created = False
    external_receipt_written = False
    try:
        source_zip = temporary / source_name
        pdf_zip = temporary / pdf_name
        validation_zip = temporary / validation_name
        source_projection, source_expectations, source_check = (
            build_sanitized_git_archive(
                repository,
                commit,
                tree,
                f"{PROJECT_SLUG}-{label}/",
                source_zip,
                account_token=account_token,
            )
        )
        deterministic_zip(
            pdf_zip,
            [(str(item["name"]), item["source"]) for item in artifacts],
        )
        deterministic_zip(
            validation_zip,
            [(str(item["name"]), item["source"]) for item in receipt_inputs],
        )

        source_check = inspect_zip(
            source_zip,
            expected_files=source_expectations,
            required_prefix=f"{PROJECT_SLUG}-{label}/",
            scan_public_text=True,
            allow_redacted_provenance_paths=True,
            account_token=account_token,
        )
        artifact_expectations = {
            str(item["name"]): item for item in artifacts
        }
        pdf_check = inspect_zip(pdf_zip, expected_files=artifact_expectations)
        receipt_expectations = {
            str(item["name"]): item for item in receipt_inputs
        }
        validation_check = inspect_zip(
            validation_zip,
            expected_files=receipt_expectations,
            scan_public_text=True,
            account_token=account_token,
        )

        source_identity = file_identity(source_zip)
        pdf_identity = file_identity(pdf_zip)
        validation_identity = file_identity(validation_zip)

        official_baseline = safe_mapping_value(
            build_receipt, "composition", "authority_commit"
        )
        if not isinstance(official_baseline, str):
            official_baseline = None
        readme_data = build_readme(
            profile=profile,
            display_label=display_label,
            commit=commit,
            tree=tree,
            source_name=source_name,
            pdf_name=pdf_name,
            validation_name=validation_name,
            artifacts=artifacts,
            receipt_names=[str(item["name"]) for item in receipt_inputs],
            official_baseline=official_baseline,
            source_redacted_members=source_projection["public_projection"][
                "redacted_member_count"
            ],
            source_redaction_count=source_projection["public_projection"][
                "replacement_count"
            ],
            semantic_scope=semantic_scope_value,
        )
        assert_no_local_path_bytes(
            readme_data,
            public_name="README.md",
            account_token=account_token,
        )
        readme_path = temporary / "README.md"
        write_new(readme_path, readme_data, role="README.md")
        readme_identity = file_identity(readme_path)

        release_value = prepare_release(
            profile=profile,
            label=label,
            display_label=display_label,
            release_id=release_id,
            created_utc=created_utc,
            commit=commit,
            tree=tree,
            source_binding=source_binding,
            build_receipt=build_receipt,
            build_receipt_identity=build_receipt_identity,
            artifacts=artifacts,
            receipt_identities=receipt_inputs,
            source_zip_identity=source_identity,
            pdf_zip_identity=pdf_identity,
            validation_zip_identity=validation_identity,
            readme_identity=readme_identity,
            source_check=source_check,
            source_projection=source_projection,
            pdf_check=pdf_check,
            validation_check=validation_check,
        )
        release_data = json_bytes(release_value)
        assert_no_local_path_bytes(
            release_data,
            public_name="RELEASE.json",
            account_token=account_token,
        )
        release_path = temporary / "RELEASE.json"
        write_new(release_path, release_data, role="RELEASE.json")
        release_identity = file_identity(release_path)

        checksum_inputs = [
            readme_identity,
            release_identity,
            pdf_identity,
            source_identity,
            validation_identity,
        ]
        checksum_lines = [
            f"{item['sha256']}  {item['name']}"
            for item in sorted(
                checksum_inputs, key=lambda value: str(value["name"])
            )
        ]
        checksum_data = (("\n".join(checksum_lines)) + "\n").encode("ascii")
        verify_checksum_inventory(checksum_data, checksum_inputs)
        checksum_path = temporary / "SHA256SUMS.txt"
        write_new(checksum_path, checksum_data, role="SHA256SUMS.txt")
        checksum_identity = file_identity(checksum_path)

        release_assets = sorted(
            [
                readme_identity,
                release_identity,
                checksum_identity,
                pdf_identity,
                source_identity,
                validation_identity,
            ],
            key=lambda value: str(value["name"]),
        )
        if profile == EGA_SOURCE_PROFILE:
            package_receipt_schema = (
                "unofficial-stacks-project-ai-drafts-ega-source-"
                "preservation-package-build/v1"
            )
        elif profile == EGA_SEMANTIC_PROFILE:
            package_receipt_schema = (
                "unofficial-ai-integrated-stacks-ega-semantic-"
                "preservation-package-build/v1"
            )
        else:
            package_receipt_schema = (
                "unofficial-ai-integrated-stacks-preservation-package-build/v2"
            )
        package_receipt_value = {
            "schema": package_receipt_schema,
            "status": "PASS",
            "created_utc": created_utc,
            "release": release_id,
            "source": {"commit": commit, "tree": tree},
            "release_source_binding": source_binding,
            "release_assets": [
                public_file_member(item) for item in release_assets
            ],
            "archives": {
                "source": {
                    "name": source_name,
                    "entry_count": source_check["entry_count"],
                    "file_count": source_check["file_count"],
                    "member_tuple_set_sha256": source_check[
                        "member_tuple_set_sha256"
                    ],
                    "privacy_redaction_manifest": source_projection[
                        "public_projection"
                    ]["added_manifest_member"],
                    "redacted_member_count": source_projection[
                        "public_projection"
                    ]["redacted_member_count"],
                    "replacement_count": source_projection["public_projection"][
                        "replacement_count"
                    ],
                    "private_git_archive": source_projection[
                        "private_git_archive"
                    ],
                    "redactions": source_projection["redactions"],
                },
                "pdfs": {
                    "name": pdf_name,
                    "member_count": pdf_check["file_count"],
                    "member_tuple_set_sha256": pdf_check[
                        "member_tuple_set_sha256"
                    ],
                    "members": [public_pdf_member(item) for item in artifacts],
                },
                "validation": {
                    "name": validation_name,
                    "member_count": validation_check["file_count"],
                    "member_tuple_set_sha256": validation_check[
                        "member_tuple_set_sha256"
                    ],
                    "members": [
                        public_file_member(item) for item in receipt_inputs
                    ],
                },
            },
            "checks": {
                "release_asset_count": 6,
                "source_projection_reopen_and_listing": "PASS",
                "pdf_listing_and_member_hashes": "PASS",
                "validation_listing_and_member_hashes": "PASS",
                "checksum_inventory": "PASS",
                "release_metadata_and_validation_local_absolute_paths_absent": True,
                "public_text_local_account_names_absent": True,
                "source_archive_local_account_names_absent": True,
                "source_archive_is_commit_bound_sanitized_projection": True,
                "source_archive_differs_only_by_declared_redactions_and_manifest": True,
                "source_archive_unchanged_members_byte_identical": True,
                "source_archive_account_redacted_provenance_paths_allowed": True,
                "package_receipt_is_release_asset": False,
                "release_commit_descends_from_build_source": True,
                "build_relevant_intervening_changes": 0,
            },
        }
        if profile in {EGA_SEMANTIC_PROFILE, EGA_SOURCE_PROFILE}:
            package_receipt_value["profile"] = profile
            package_receipt_value["scope"] = dict(semantic_scope_value or {})
        if profile == EGA_SOURCE_PROFILE:
            package_receipt_value["checks"].update(
                {
                    "ega_source_checkpoint_and_build_binding_exact": True,
                    "ega_source_base_content_build_release_ancestry": True,
                    "ega_source_proof_and_declared_dossier_hash_bound": True,
                    "ega_source_root_tex_and_dossier_frozen_after_content": True,
                    "ega_source_post_build_tex_mutations": 0,
                    "ega_source_registry_tag_composition_mutations": 0,
                }
            )
        package_receipt_data = json_bytes(package_receipt_value)
        assert_no_local_path_bytes(
            package_receipt_data,
            public_name="package receipt",
            account_token=account_token,
        )
        if receipt_inside_staging:
            write_new(
                temporary / receipt_path.name,
                package_receipt_data,
                role="package receipt",
            )

        staged_files = [temporary / name for name in sorted(release_asset_names)]
        if receipt_inside_staging:
            staged_files.append(temporary / receipt_path.name)
        if not staging.exists():
            staging.mkdir(parents=True)
            staging_created = True
        for source in staged_files:
            destination = staging / source.name
            if destination.exists():
                raise PackageError("staging destination changed during packaging")
            os.replace(source, destination)
            moved.append(destination)

        for identity in release_assets:
            final_path = staging / str(identity["name"])
            final_identity = file_identity(final_path)
            if (
                final_identity["bytes"] != identity["bytes"]
                or final_identity["sha256"] != identity["sha256"]
            ):
                raise PackageError("a staged release asset failed final identity check")
        verify_checksum_inventory(
            (staging / "SHA256SUMS.txt").read_bytes(), checksum_inputs
        )

        if not receipt_inside_staging:
            write_new(receipt_path, package_receipt_data, role="package receipt")
            external_receipt_written = True

        result = {
            "status": "PASS",
            "release": release_id,
            "source_commit": commit,
            "source_tree": tree,
            "release_asset_count": 6,
            "pdf_members": pdf_check["file_count"],
            "validation_members": validation_check["file_count"],
            "source_archive_entries": source_check["entry_count"],
            "package_receipt": (
                "inside staging" if receipt_inside_staging else "outside staging"
            ),
        }
        if profile in {EGA_SEMANTIC_PROFILE, EGA_SOURCE_PROFILE}:
            result["profile"] = profile
            result["scope_closed"] = semantic_scope_value["closed"]
            result["continuation"] = semantic_scope_value["continuation"]
        return result
    except Exception:
        if external_receipt_written:
            try:
                receipt_path.unlink(missing_ok=True)
            except OSError:
                pass
        for path in reversed(moved):
            try:
                path.unlink(missing_ok=True)
            except OSError:
                pass
        if staging_created:
            try:
                staging.rmdir()
            except OSError:
                pass
        raise
    finally:
        shutil.rmtree(temporary, ignore_errors=True)


def main(argv: Sequence[str] | None = None) -> int:
    args = parse_args(argv)
    try:
        summary = run(args)
    except PackageError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
