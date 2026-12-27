#!/usr/bin/env python3
"""OSV vulnerability scan for D20 local-GPU installer pins and upstream requirement files."""

from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.error
import urllib.request
from collections import defaultdict
from pathlib import Path
from typing import Any

SKILL_DIR = Path(__file__).resolve().parents[1]
PINS_PATH = SKILL_DIR / "references" / "upstream-pins.json"
OSV_QUERY = "https://api.osv.dev/v1/query"
OSV_QUERYBATCH = "https://api.osv.dev/v1/querybatch"
RAW_GITHUB = "https://raw.githubusercontent.com"

# Upstream requirement paths at pinned commits (repo path from pins.repos.*.url).
UPSTREAM_REQ_PATHS: dict[str, list[str]] = {
    "comfyui": ["requirements.txt"],
    "trellis2": [],  # setup.sh only; torch stack comes from D20 pins
    "skintokens": ["requirements.txt"],
    "kimodo": ["pyproject.toml"],
    "qwen3_tts": ["pyproject.toml"],
    "stable_audio_3": ["pyproject.toml"],
    "hunyuan3d_21": ["requirements.txt"],
}

PIN_LINE = re.compile(
    r"^(?P<name>[A-Za-z0-9][A-Za-z0-9._-]*)\s*(?:==|>=|<=|~=|!=)\s*(?P<op>[=<>!~]+)?\s*(?P<ver>[0-9][^\s,;#]*)",
    re.MULTILINE,
)
PIN_TOML = re.compile(
    r'["\'](?P<name>[a-zA-Z0-9][a-zA-Z0-9._-]*)==(?P<ver>[0-9][^"\']*)["\']',
)
PIN_TOML_GTE = re.compile(
    r'["\'](?P<name>[a-zA-Z0-9][a-zA-Z0-9._-]*)>=([0-9][^"\']*)["\']',
)


def load_pins() -> dict[str, Any]:
    return json.loads(PINS_PATH.read_text(encoding="utf-8"))


def normalize_pkg(name: str) -> str:
    return name.lower().replace("_", "-")


def parse_requirements_text(text: str) -> list[tuple[str, str, str]]:
    """Return (name, version, source_hint) with best-effort pins."""
    found: list[tuple[str, str, str]] = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or line.startswith("-"):
            continue
        if line.startswith("["):
            continue
        m = PIN_LINE.match(line)
        if m:
            found.append((normalize_pkg(m.group("name")), m.group("ver"), "requirements"))
            continue
        # bare package name (e.g. ComfyUI `torch`)
        if re.match(r"^[A-Za-z0-9][A-Za-z0-9._-]*$", line):
            found.append((normalize_pkg(line), "*", "requirements-unpinned"))
    for m in PIN_TOML.finditer(text):
        found.append((normalize_pkg(m.group("name")), m.group("ver"), "pyproject"))
    return found


def installer_stacks(pins: dict[str, Any]) -> list[tuple[str, str, str, str]]:
    """(tool, package, version, origin) from upstream-pins python_stack sections + core bootstrap."""
    rows: list[tuple[str, str, str, str]] = []
    for key, data in pins.items():
        if not key.endswith("_python_stack") or not isinstance(data, dict):
            continue
        tool = key.removesuffix("_python_stack")
        for pkg in ("torch", "torchvision", "torchaudio", "transformers", "flash_attn", "huggingface_hub"):
            ver = data.get(pkg)
            if ver:
                rows.append((tool, normalize_pkg(pkg.replace("_", "-")), str(ver), f"upstream-pins:{key}"))
    hf = pins.get("hf_client") or {}
    if hf.get("huggingface_hub"):
        rows.append(("_bootstrap", "huggingface-hub", str(hf["huggingface_hub"]), "upstream-pins:hf_client"))
    return rows


def fetch_upstream_file(repo_url: str, commit: str, path: str) -> str | None:
    # https://github.com/org/repo.git -> raw .../org/repo/commit/path
    slug = repo_url.replace("https://github.com/", "").replace(".git", "")
    url = f"{RAW_GITHUB}/{slug}/{commit}/{path}"
    try:
        with urllib.request.urlopen(url, timeout=60) as resp:
            return resp.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError:
        return None


def osv_query_batch(queries: list[dict[str, Any]]) -> list[dict[str, Any]]:
    body = json.dumps({"queries": queries}).encode("utf-8")
    req = urllib.request.Request(
        OSV_QUERYBATCH,
        data=body,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    return data.get("results") or []


def query_osv(packages: list[tuple[str, str, str, str]]) -> dict[str, Any]:
    """Deduplicated advisory report keyed by id."""
    seen_pkg: set[tuple[str, str]] = set()
    queries: list[dict[str, Any]] = []
    meta: list[tuple[str, str, str, str]] = []
    for tool, name, version, origin in packages:
        if version in ("*", ""):
            continue
        key = (name, version)
        if key in seen_pkg:
            continue
        seen_pkg.add(key)
        queries.append({"package": {"name": name, "ecosystem": "PyPI"}, "version": version})
        meta.append((tool, name, version, origin))

    advisories: dict[str, dict[str, Any]] = {}
    by_tool: dict[str, set[str]] = defaultdict(set)
    chunk = 500
    for i in range(0, len(queries), chunk):
        results = osv_query_batch(queries[i : i + chunk])
        for (tool, name, version, origin), result in zip(meta[i : i + chunk], results, strict=False):
            for vuln in result.get("vulns") or []:
                vid = vuln.get("id") or vuln.get("summary", "unknown")
                if vid not in advisories:
                    advisories[vid] = {
                        "id": vid,
                        "summary": vuln.get("summary", ""),
                        "affected_packages": [],
                    }
                advisories[vid]["affected_packages"].append(
                    {"tool": tool, "package": name, "version": version, "origin": origin}
                )
                by_tool[tool].add(vid)

    return {
        "distinct_advisory_count": len(advisories),
        "advisories": sorted(advisories.values(), key=lambda x: x["id"]),
        "advisory_ids_by_tool": {k: sorted(v) for k, v in sorted(by_tool.items())},
        "package_queries": len(queries),
    }


def collect_packages(pins: dict[str, Any]) -> list[tuple[str, str, str, str]]:
    packages = installer_stacks(pins)
    repos = pins.get("repos") or {}
    for tool, paths in UPSTREAM_REQ_PATHS.items():
        meta = repos.get(tool) or {}
        url, commit = meta.get("url"), meta.get("commit")
        if not url or not commit:
            continue
        for path in paths:
            text = fetch_upstream_file(url, commit, path)
            if text is None:
                continue
            for name, ver, _kind in parse_requirements_text(text):
                packages.append((tool, name, ver, f"upstream:{tool}@{commit[:12]}:{path}"))
    return packages


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--out",
        type=Path,
        help="Write JSON report to this path (default: stdout only)",
    )
    parser.add_argument("--pins", type=Path, default=PINS_PATH, help="upstream-pins.json path")
    args = parser.parse_args()

    pins = json.loads(args.pins.read_text(encoding="utf-8"))
    packages = collect_packages(pins)
    report = {
        "pins_review_date": pins.get("review_date"),
        "pins_path": str(args.pins),
        "package_rows": len(packages),
        "osv": query_osv(packages),
    }
    text = json.dumps(report, indent=2)
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(text + "\n", encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())