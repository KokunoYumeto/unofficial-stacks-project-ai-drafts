#!/usr/bin/env python3
"""Anonymously verify matching GitHub and Zenodo semantic-release assets."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import urllib.parse
import urllib.request
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


CHUNK = 1024 * 1024


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def sha256_path(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(CHUNK), b""):
            digest.update(chunk)
    return digest.hexdigest().upper()


def request_json(url: str) -> tuple[dict[str, Any], str]:
    request = urllib.request.Request(
        url,
        headers={"Accept": "application/json", "User-Agent": "codex-public-readback"},
    )
    with urllib.request.urlopen(request, timeout=120) as response:
        if response.status != 200:
            raise RuntimeError(f"Unexpected HTTP status {response.status}: {url}")
        value = json.loads(response.read().decode("utf-8"))
        final_url = response.geturl()
    if not isinstance(value, dict):
        raise RuntimeError(f"Expected JSON object: {url}")
    return value, final_url


def download(url: str, destination: Path) -> tuple[int, str, str]:
    destination.parent.mkdir(parents=True, exist_ok=True)
    partial = destination.with_name(destination.name + ".part")
    digest = hashlib.sha256()
    size = 0
    request = urllib.request.Request(url, headers={"User-Agent": "codex-public-readback"})
    try:
        with urllib.request.urlopen(request, timeout=300) as response, partial.open("wb") as out:
            if response.status != 200:
                raise RuntimeError(f"Unexpected HTTP status {response.status}: {url}")
            final_url = response.geturl()
            for chunk in iter(lambda: response.read(CHUNK), b""):
                digest.update(chunk)
                size += len(chunk)
                out.write(chunk)
            out.flush()
            os.fsync(out.fileno())
        os.replace(partial, destination)
    finally:
        if partial.exists():
            partial.unlink()
    return size, digest.hexdigest().upper(), urllib.parse.urlparse(final_url).hostname or ""


def member_tuple_digest(rows: list[dict[str, Any]]) -> str:
    lines = [
        f"{row['sha256']}|{row['bytes']}|{row['name']}"
        for row in sorted(rows, key=lambda item: str(item["name"]))
    ]
    return hashlib.sha256((("\n".join(lines)) + "\n").encode("utf-8")).hexdigest().upper()


def inspect_zip(path: Path) -> dict[str, Any]:
    rows: list[dict[str, Any]] = []
    with zipfile.ZipFile(path, "r") as archive:
        infos = archive.infolist()
        names = [info.filename for info in infos]
        if len(names) != len(set(names)) or len(names) != len({name.casefold() for name in names}):
            raise RuntimeError(f"Duplicate ZIP member: {path.name}")
        bad = archive.testzip()
        if bad is not None:
            raise RuntimeError(f"ZIP CRC failure in {path.name}: {bad}")
        for info in infos:
            if info.is_dir():
                continue
            digest = hashlib.sha256()
            size = 0
            with archive.open(info, "r") as member:
                for chunk in iter(lambda: member.read(CHUNK), b""):
                    digest.update(chunk)
                    size += len(chunk)
            if size != info.file_size:
                raise RuntimeError(f"ZIP member size mismatch in {path.name}: {info.filename}")
            rows.append(
                {
                    "name": info.filename,
                    "bytes": size,
                    "sha256": digest.hexdigest().upper(),
                    "crc32": f"{info.CRC:08X}",
                }
            )
    rows.sort(key=lambda item: str(item["name"]))
    return {
        "status": "PASS",
        "entry_count": len(infos),
        "member_count": len(rows),
        "member_tuple_set_sha256": member_tuple_digest(rows),
        "members": rows,
    }


def write_json_atomic(path: Path, value: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    partial = path.with_name(path.name + ".tmp")
    with partial.open("w", encoding="utf-8", newline="\n") as handle:
        json.dump(value, handle, ensure_ascii=False, indent=2)
        handle.write("\n")
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(partial, path)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--asset-dir", type=Path, required=True)
    parser.add_argument("--package-receipt", type=Path, required=True)
    parser.add_argument("--github-repository", required=True)
    parser.add_argument("--github-tag", required=True)
    parser.add_argument("--github-release-id", type=int, required=True)
    parser.add_argument("--zenodo-record-id", type=int, required=True)
    parser.add_argument("--download-dir", type=Path, required=True)
    parser.add_argument("--receipt", type=Path, required=True)
    args = parser.parse_args()

    package = json.loads(args.package_receipt.read_text(encoding="utf-8"))
    if package.get("status") != "PASS":
        raise RuntimeError("Package receipt is not PASS")
    expected = {
        row["name"]: {"bytes": int(row["bytes"]), "sha256": str(row["sha256"]).upper()}
        for row in package.get("release_assets", [])
    }
    if len(expected) != 6:
        raise RuntimeError("Package receipt does not bind six assets")
    local_names = {path.name for path in args.asset_dir.iterdir() if path.is_file()}
    if local_names != set(expected):
        raise RuntimeError("Local asset inventory differs from package receipt")
    local_zip_checks: dict[str, dict[str, Any]] = {}
    for name, identity in expected.items():
        path = args.asset_dir / name
        if path.stat().st_size != identity["bytes"] or sha256_path(path) != identity["sha256"]:
            raise RuntimeError(f"Local frozen identity mismatch: {name}")
        if name.endswith(".zip"):
            local_zip_checks[name] = inspect_zip(path)

    github_release_url = (
        f"https://github.com/{args.github_repository}/releases/tag/"
        f"{urllib.parse.quote(args.github_tag, safe='')}"
    )
    github_page_request = urllib.request.Request(
        github_release_url,
        headers={"User-Agent": "codex-public-readback"},
    )
    with urllib.request.urlopen(github_page_request, timeout=120) as response:
        if response.status != 200:
            raise RuntimeError("GitHub release page is not anonymously public")
        response.read(1024)
    github_assets = {
        name: {
            "browser_download_url": (
                f"https://github.com/{args.github_repository}/releases/download/"
                f"{urllib.parse.quote(args.github_tag, safe='')}/"
                f"{urllib.parse.quote(name, safe='')}"
            )
        }
        for name in expected
    }

    zenodo_record, _ = request_json(f"https://zenodo.org/api/records/{args.zenodo_record_id}")
    if zenodo_record.get("metadata", {}).get("access_right") != "open":
        raise RuntimeError("Zenodo successor is not open access")
    zenodo_assets = {row.get("key"): row for row in zenodo_record.get("files", [])}
    if set(zenodo_assets) != set(expected):
        raise RuntimeError("Zenodo inventory differs from package receipt")

    if args.download_dir.exists():
        shutil.rmtree(args.download_dir)
    args.download_dir.mkdir(parents=True)
    hosts: dict[str, dict[str, Any]] = {}
    for host_name in ("github", "zenodo"):
        destination_root = args.download_dir / host_name
        asset_rows: list[dict[str, Any]] = []
        for name in sorted(expected):
            if host_name == "github":
                url = github_assets[name].get("browser_download_url")
            else:
                links = zenodo_assets[name].get("links", {})
                url = links.get("self") or links.get("download")
            if not isinstance(url, str) or not url.startswith("https://"):
                raise RuntimeError(f"Missing anonymous download URL: {host_name}/{name}")
            destination = destination_root / name
            size, sha256, final_host = download(url, destination)
            if size != expected[name]["bytes"] or sha256 != expected[name]["sha256"]:
                raise RuntimeError(f"Anonymous identity mismatch: {host_name}/{name}")
            row: dict[str, Any] = {
                "name": name,
                "bytes": size,
                "sha256": sha256,
                "anonymous_url": url,
                "final_host": final_host,
                "status": "PASS",
            }
            if name.endswith(".zip"):
                row["zip_reopen"] = inspect_zip(destination)
                local_check = local_zip_checks[name]
                if (
                    row["zip_reopen"]["entry_count"] != local_check["entry_count"]
                    or row["zip_reopen"]["member_count"] != local_check["member_count"]
                    or row["zip_reopen"]["member_tuple_set_sha256"]
                    != local_check["member_tuple_set_sha256"]
                ):
                    raise RuntimeError(f"ZIP listing/member tuple mismatch: {host_name}/{name}")
            asset_rows.append(row)
        hosts[host_name] = {
            "status": "PASS",
            "download_count": len(asset_rows),
            "download_bytes": sum(int(row["bytes"]) for row in asset_rows),
            "assets": asset_rows,
        }

    for name in sorted(expected):
        left = next(row for row in hosts["github"]["assets"] if row["name"] == name)
        right = next(row for row in hosts["zenodo"]["assets"] if row["name"] == name)
        if (left["bytes"], left["sha256"]) != (right["bytes"], right["sha256"]):
            raise RuntimeError(f"Cross-host identity mismatch: {name}")
        if name.endswith(".zip") and left["zip_reopen"]["member_tuple_set_sha256"] != right["zip_reopen"]["member_tuple_set_sha256"]:
            raise RuntimeError(f"Cross-host ZIP tuple mismatch: {name}")

    receipt = {
        "schema": "ega-semantic-public-assets-readback/v1",
        "created_utc": utc_now(),
        "status": "PASS",
        "github": {
            "repository": args.github_repository,
            "tag": args.github_tag,
            "release_id": args.github_release_id,
            "release_url": github_release_url,
            **hosts["github"],
        },
        "zenodo": {
            "record_id": args.zenodo_record_id,
            "doi": zenodo_record.get("doi"),
            "concept_doi": zenodo_record.get("conceptdoi"),
            "access_right": "open",
            **hosts["zenodo"],
        },
        "cross_host": {
            "asset_count_each": 6,
            "asset_bytes_each": hosts["github"]["download_bytes"],
            "anonymous_downloads": 12,
            "downloaded_bytes": hosts["github"]["download_bytes"] + hosts["zenodo"]["download_bytes"],
            "all_asset_identities_equal": True,
            "all_six_zip_instances_reopened": True,
            "all_zip_crc_checks": "PASS",
            "all_zip_member_tuple_sets_equal_by_filename": True,
        },
    }
    serialized = json.dumps(receipt, ensure_ascii=False)
    profile_name = Path.home().name
    if profile_name.casefold() in serialized.casefold() or "C:\\Users\\" in serialized:
        raise RuntimeError("Sanitized receipt contains local profile data")
    write_json_atomic(args.receipt, receipt)
    print(json.dumps({"status": "PASS", "receipt": args.receipt.name, "cross_host": receipt["cross_host"]}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
