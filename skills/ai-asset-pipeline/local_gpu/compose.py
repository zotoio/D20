"""Compose D20 + admitted external skills for UHD AAA workflows (metadata only)."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

ORCH_DIR = Path(__file__).resolve().parents[2] / "d20-orchestrator"
ADMISSIONS = ORCH_DIR / "references" / "external-skill-admissions.json"
COMPOSE = ORCH_DIR / "references" / "uhd-aaa-compose.json"


def compose_workflow(phase: str, preset: str) -> dict[str, Any]:
    data = json.loads(COMPOSE.read_text(encoding="utf-8"))
    phases = data["phases"]
    if phase not in phases:
        return {"ok": False, "issues": [f"unknown_phase:{phase}"]}
    entry = phases[phase]
    skills = entry["skills"]
    if preset == "prototype":
        skills = [s for s in skills if s.get("min_preset", "prototype") == "prototype" or not s.get("uhd_only")]
    elif preset == "uhd_production":
        skills = skills + [s for s in entry.get("uhd_additions", [])]
    compact = [
        {
            "skill": s["id"],
            "path": s["path"],
            "load": s.get("load", "reference"),
            "why": s.get("why", "")[:120],
        }
        for s in skills
    ]
    return {
        "ok": True,
        "phase": phase,
        "preset": preset,
        "skills": compact,
        "ai_scope": entry.get("ai_scope", "design_and_scaffold_only"),
        "deterministic_after": entry.get("deterministic_after", "production_handoff"),
    }


def check_external_skill(skill_id: str, source: str, commit: str) -> dict[str, Any]:
    if not ADMISSIONS.is_file():
        return {"admitted": False, "issues": ["admissions_file_missing"]}
    reg = json.loads(ADMISSIONS.read_text(encoding="utf-8"))
    for row in reg.get("admitted", []):
        if row["skill_id"] == skill_id and row["source"] == source and row["commit"].startswith(commit[:7]):
            return {"admitted": True, "skill_id": skill_id, "controls": reg.get("controls", [])}
    return {
        "admitted": False,
        "issues": ["not_in_admission_registry"],
        "hint": "Add via human security review; agents cannot self-admit.",
    }