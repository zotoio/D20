#!/usr/bin/env python3
"""OSV scan for D20 local-GPU installer *effective* installs vs upstream declarations."""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
from collections import defaultdict
from pathlib import Path
from typing import Any

SKILL_DIR = Path(__file__).resolve().parents[1]
PIN_PATH = SKILL_DIR / "references" / "upstream-pins.json"
OSV_QUERYBATCH = "https://api.osv.dev/v1/querybatch"
RAW_GITHUB = "https://raw.githubusercontent.com"

sys.path.insert(0, str(SKILL_DIR))
from local_gpu.install import constraints as install_constraints  # noqa: E402

UPSTREAM_REQ_PATHS: dict[str, list[str]] = {
    "comfyui": ["requirements.txt"],
    "skintokens": ["requirements.txt"],
    "kimodo": ["pyproject.toml"],
    "qwen3_tts": ["pyproject.toml"],
    "stable_audio_3": ["pyproject.toml"],
    "hunyuan3d_21": ["requirements.txt"],
}
BUNDLED_REQ_PATHS: dict[str, str] = {
    "ace_step": "requirements.txt",
}

PIN_LINE = re.compile(
    r"^(?P<name>[A-Za-z0-9][A-Za-z0-9._-]*)\s*(?P<op>==|>=|<=|~=|!=)\s*(?P<ver>[0-9][^\s,;#]*)"
)
CANONICAL_PREFIXES = ("CVE-", "PYSEC-", "GHSA-", "MAL-", "RUSTSEC-", "GO-")
PIN_TOML = re.compile(r'["\'](?P<name>[a-zA-Z0-9][a-zA-Z0-9._-]*)==(?P<ver>[0-9][^"\']*)["\']')
INSTALLER_TOOLS = (
    "comfyui",
    "trellis2",
    "skintokens",
    "kimodo",
    "qwen3_tts",
    "stable_audio_3",
    "hunyuan3d_21",
    "ace_step",
)


def normalize_pkg(name: str) -> str:
    return name.lower().replace("_", "-").split("[", 1)[0]


def parse_requirements_text(text: str) -> list[tuple[str, str, str]]:
    """Return (package, version, operator). Unpinned deps use operator ``*``."""
    found: list[tuple[str, str, str]] = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or line.startswith("-") or line.startswith("["):
            continue
        m = PIN_LINE.match(line)
        if m:
            found.append((normalize_pkg(m.group("name")), m.group("ver"), m.group("op")))
            continue
        if re.match(r"^[A-Za-z0-9][A-Za-z0-9._-]*$", line):
            found.append((normalize_pkg(line), "*", "*"))
    for m in PIN_TOML.finditer(text):
        found.append((normalize_pkg(m.group("name")), m.group("ver"), "=="))
    return found


def vulnerability_canonical_id(vuln: dict[str, Any]) -> str:
    ids = [vuln.get("id")] + list(vuln.get("aliases") or [])
    clean = [str(i) for i in ids if i]
    for prefix in CANONICAL_PREFIXES:
        for ident in clean:
            if ident.startswith(prefix):
                return ident
    return clean[0] if clean else "unknown"


def dedupe_package_rows(rows: list[tuple[str, str, str, str]]) -> list[tuple[str, str, str, str]]:
    seen: set[tuple[str, str, str]] = set()
    out: list[tuple[str, str, str, str]] = []
    for tool, name, version, origin in rows:
        key = (tool, name, version)
        if key in seen:
            continue
        seen.add(key)
        out.append((tool, name, version, origin))
    return out


def fetch_upstream_file(repo_url: str, commit: str, path: str) -> str | None:
    slug = repo_url.replace("https://github.com/", "").replace(".git", "")
    url = f"{RAW_GITHUB}/{slug}/{commit}/{path}"
    try:
        with urllib.request.urlopen(url, timeout=60) as resp:
            return resp.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError:
        return None


def osv_query_batch(queries: list[dict[str, Any]]) -> list[dict[str, Any]]:
    if not queries:
        return []
    body = json.dumps({"queries": queries}).encode("utf-8")
    req = urllib.request.Request(
        OSV_QUERYBATCH, data=body, headers={"Content-Type": "application/json"}, method="POST"
    )
    with urllib.request.urlopen(req, timeout=180) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    return data.get("results") or []


def osv_report(
    packages: list[tuple[str, str, str, str]],
) -> tuple[dict[str, dict[str, Any]], dict[str, set[str]], int]:
    """Return (advisories_by_canonical_id, canonical_ids_by_tool, raw_osv_vuln_records)."""
    seen: set[tuple[str, str]] = set()
    queries: list[dict[str, Any]] = []
    meta: list[tuple[str, str, str, str]] = []
    for tool, name, version, origin in packages:
        if not version or version == "*":
            continue
        clean = re.split(r"[+;]", version, maxsplit=1)[0]
        key = (name, clean)
        if key in seen:
            continue
        seen.add(key)
        queries.append({"package": {"name": name, "ecosystem": "PyPI"}, "version": clean})
        meta.append((tool, name, clean, origin))

    advisories: dict[str, dict[str, Any]] = {}
    by_tool: dict[str, set[str]] = defaultdict(set)
    alias_index: dict[str, str] = {}
    raw_records = 0
    for i in range(0, len(queries), 500):
        results = osv_query_batch(queries[i : i + 500])
        for row, result in zip(meta[i : i + 500], results, strict=False):
            tool, name, version, origin = row
            for vuln in result.get("vulns") or []:
                raw_records += 1
                canonical = vulnerability_canonical_id(vuln)
                osv_id = vuln.get("id") or canonical
                all_ids = [osv_id, canonical] + list(vuln.get("aliases") or [])
                for ident in all_ids:
                    if ident:
                        alias_index[str(ident)] = canonical
                if canonical not in advisories:
                    advisories[canonical] = {
                        "canonical_id": canonical,
                        "osv_ids": [],
                        "aliases": [],
                        "summary": vuln.get("summary", ""),
                        "occurrences": [],
                    }
                entry = advisories[canonical]
                if osv_id and osv_id not in entry["osv_ids"]:
                    entry["osv_ids"].append(osv_id)
                for alias in vuln.get("aliases") or []:
                    if alias and alias not in entry["aliases"]:
                        entry["aliases"].append(alias)
                if not entry.get("summary"):
                    entry["summary"] = vuln.get("summary", "")
                entry["occurrences"].append(
                    {"tool": tool, "package": name, "version": version, "origin": origin, "osv_id": osv_id}
                )
                by_tool[tool].add(canonical)
    return advisories, {k: sorted(v) for k, v in sorted(by_tool.items())}, raw_records


def pytorch_specs(stack: dict[str, Any]) -> list[str]:
    if not stack.get("torch"):
        return []
    specs = [
        f"torch=={stack['torch']}",
        f"torchvision=={stack['torchvision']}" if stack.get("torchvision") else "",
        f"torchaudio=={stack['torchaudio']}" if stack.get("torchaudio") else "",
    ]
    return [s for s in specs if s]


def pip_dry_run_packages(
    specs: list[str], index_url: str | None, extra_index_url: str | None = None
) -> list[tuple[str, str]]:
    """Resolve transitive PyPI packages via ``pip install --dry-run --report``."""
    if not specs:
        return []
    report_path = Path(tempfile.gettempdir()) / f"d20-pip-report-{abs(hash(tuple(specs)))}.json"
    cmd = [sys.executable, "-m", "pip", "install", "--dry-run", "--report", str(report_path), *specs]
    if index_url:
        cmd.extend(["--index-url", index_url])
        extra = extra_index_url or (
            None if index_url.rstrip("/").endswith("pypi.org/simple") else "https://pypi.org/simple"
        )
        if extra:
            cmd.extend(["--extra-index-url", extra])
    try:
        subprocess.run(cmd, check=True, capture_output=True, text=True, timeout=300)
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired):
        return [(normalize_pkg(s.split("==")[0]), s.split("==", 1)[1]) for s in specs if "==" in s]
    if not report_path.is_file():
        return []
    data = json.loads(report_path.read_text(encoding="utf-8"))
    out: list[tuple[str, str]] = []
    for item in data.get("install") or []:
        meta = item.get("metadata") or {}
        name = meta.get("name")
        ver = meta.get("version")
        if name and ver:
            out.append((normalize_pkg(name), str(ver).split("+", 1)[0]))
    report_path.unlink(missing_ok=True)
    return out


def installed_packages_for_tool(tool: str, pins: dict[str, Any]) -> list[tuple[str, str, str, str]]:
    rows: list[tuple[str, str, str, str]] = []
    stack_key = f"{tool}_python_stack"
    stack = pins.get(stack_key) or {}
    index = stack.get("pytorch_index")
    extra_index = stack.get("pytorch_extra_index")
    direct_specs = pytorch_specs(stack)
    for name, ver in install_constraints.merged_pins(tool).items():
        direct_specs.append(f"{name}=={ver}")
    for name, ver, origin in install_constraints.effective_install_specs(pins, tool):
        rows.append((tool, name, ver, origin))
    for name, ver in pip_dry_run_packages(direct_specs, index, extra_index):
        origin = "resolved_transitive" if (name, ver) not in {(r[1], r[2]) for r in rows} else "resolved_direct"
        rows.append((tool, name, ver, f"pip_resolve:{tool}:{origin}"))
    return dedupe_package_rows(rows)


def upstream_packages_for_tool(tool: str, pins: dict[str, Any]) -> list[tuple[str, str, str, str]]:
    rows: list[tuple[str, str, str, str]] = []
    meta = (pins.get("repos") or {}).get(tool) or {}
    url, commit = meta.get("url"), meta.get("commit")
    for path in UPSTREAM_REQ_PATHS.get(tool, []):
        if not url or not commit:
            continue
        text = fetch_upstream_file(url, commit, path)
        if not text:
            continue
        for name, ver, op in parse_requirements_text(text):
            if op != "==":
                continue
            rows.append((tool, name, ver, f"upstream_decl:{tool}@{commit[:12]}:{path}"))
    return dedupe_package_rows(rows)


def bundled_packages(pins: dict[str, Any]) -> list[tuple[str, str, str, str]]:
    rows: list[tuple[str, str, str, str]] = []
    bundled = pins.get("bundled_d20") or {}
    for name, meta in bundled.items():
        if name == "mesh2motion":
            continue
        repo = meta.get("repo")
        commit = meta.get("commit")
        path = BUNDLED_REQ_PATHS.get(name)
        if not repo or not commit or not path:
            continue
        text = fetch_upstream_file(repo, commit, path)
        if not text:
            continue
        tool = name
        for pkg, ver, op in parse_requirements_text(text):
            if op != "==":
                continue
            rows.append((tool, pkg, ver, f"bundled_upstream:{commit[:12]}:{path}"))
        stack = pins.get(f"{name}_python_stack") or {}
        for spec in pytorch_specs(stack):
            pkg, ver = spec.split("==", 1)
            rows.append((tool, normalize_pkg(pkg), ver, f"bundled_installer:{name}_python_stack"))
        for pkg, ver in install_constraints.merged_pins(name).items():
            rows.append((tool, pkg, ver, f"bundled_constraints:{name}"))
        for pkg, ver in pip_dry_run_packages(
            pytorch_specs(stack) + [f"{p}=={v}" for p, v in install_constraints.merged_pins(name).items()],
            stack.get("pytorch_index"),
            stack.get("pytorch_extra_index"),
        ):
            rows.append((tool, pkg, ver, f"bundled_resolve:{name}"))
    return dedupe_package_rows(rows)


def mesh2motion_npm_scan(pins: dict[str, Any]) -> dict[str, Any]:
    conf = install_constraints.load_constraints().get("bundled_scan", {}).get("mesh2motion") or {}
    repo = conf.get("repo") or (pins.get("bundled_d20", {}).get("mesh2motion") or {}).get("repo")
    commit = conf.get("commit") or (pins.get("bundled_d20", {}).get("mesh2motion") or {}).get("commit")
    if not repo or not commit:
        return {"note": "mesh2motion scan skipped"}
    text = fetch_upstream_file(repo, commit, "package.json")
    if not text:
        return {"note": "mesh2motion package.json unavailable"}
    data = json.loads(text)
    vite_range = (data.get("devDependencies") or {}).get("vite", "")
    advisories, _, raw = osv_report(
        [("mesh2motion", "vite", "8.3.6" if "8.3.6" in vite_range else "8.3.7", "npm_dev_dependency")]
    )
    return {
        "vite_range": vite_range,
        "mitigation": "Run Mesh2Motion on 127.0.0.1; upgrade vite to >=8.3.7 when building from source (GHSA-p4f5-76q4-ffq7).",
        "distinct_vulnerabilities": len(advisories),
        "osv_vuln_records": raw,
    }


def summarize(
    advisories: dict[str, dict[str, Any]],
    by_tool: dict[str, set[str] | list[str]],
    raw_osv_records: int,
) -> dict[str, int]:
    return {
        "distinct_vulnerabilities": len(advisories),
        "osv_vuln_records": raw_osv_records,
        "tools_with_findings": sum(1 for v in by_tool.values() if v),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pins", type=Path, default=PIN_PATH)
    parser.add_argument("--out", type=Path, help="Write JSON report path")
    parser.add_argument("--skip-pip-resolve", action="store_true", help="Skip pip dry-run (faster, less complete)")
    args = parser.parse_args()

    pins = json.loads(args.pins.read_text(encoding="utf-8"))
    installed: list[tuple[str, str, str, str]] = []
    upstream: list[tuple[str, str, str, str]] = []
    if args.skip_pip_resolve:
        for tool in INSTALLER_TOOLS:
            if tool == "ace_step":
                continue
            for name, ver, origin in install_constraints.effective_install_specs(pins, tool):
                installed.append((tool, name, ver, origin))
    else:
        for tool in INSTALLER_TOOLS:
            if tool == "ace_step":
                continue
            installed.extend(installed_packages_for_tool(tool, pins))
    installed.extend(bundled_packages(pins))
    installed = dedupe_package_rows(installed)
    for tool in UPSTREAM_REQ_PATHS:
        upstream.extend(upstream_packages_for_tool(tool, pins))
    upstream = dedupe_package_rows(upstream)

    inst_adv, inst_by_tool, inst_raw = osv_report(installed)
    up_adv, up_by_tool, up_raw = osv_report(upstream)

    only_installed_ids = set(inst_adv) - set(up_adv)
    report = {
        "pins_review_date": pins.get("review_date"),
        "methodology": {
            "installed": "upstream-pins stacks + install-constraints + pip dry-run transitive resolve (exact versions only)",
            "upstream_declarations": "requirements/pyproject at pinned repo commits; only ``==`` pins are OSV-queried (``>=`` minima are not treated as installed)",
            "advisory_dedup": "OSV vuln ids merged by CVE/PYSEC/GHSA aliases into distinct_vulnerabilities",
        },
        "summary": {
            "installed": summarize(inst_adv, inst_by_tool, inst_raw),
            "upstream_declarations": summarize(up_adv, up_by_tool, up_raw),
            "advisories_unique_to_installed": len(only_installed_ids),
        },
        "installed": {
            "package_rows": len(installed),
            "distinct_vulnerabilities": len(inst_adv),
            "osv_vuln_records": inst_raw,
            "advisory_ids_by_tool": inst_by_tool,
        },
        "upstream_declarations": {
            "package_rows": len(upstream),
            "distinct_vulnerabilities": len(up_adv),
            "osv_vuln_records": up_raw,
            "advisory_ids_by_tool": up_by_tool,
        },
        "bundled": {"mesh2motion": mesh2motion_npm_scan(pins)},
        "advisories_installed_only": sorted(only_installed_ids),
    }
    text = json.dumps(report, indent=2)
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(text + "\n", encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())