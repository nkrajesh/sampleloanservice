"""Readiness score calculation (section 8 of skills/gsl-review/SKILL.md).

The LLM proposes a score, but the official score is recalculated here in code so it is
deterministic and auditable. Deterministic check failures are included.
"""
from __future__ import annotations

from typing import Any

SEVERITY_RANK = {"info": 0, "minor": 1, "major": 2, "blocker": 3}


def compute(llm_findings: list[dict[str, Any]], det_checks: list[dict[str, Any]],
            mandatory_section_missing: bool, cfg: dict[str, Any]) -> dict[str, Any]:
    r = cfg["readiness"]
    worst: dict[str, str] = {}
    items = [(f["rule_id"], f["severity"]) for f in llm_findings]
    items += [(c["rule_id"], c["severity"]) for c in det_checks if not c["passed"] and c["severity"]]
    for rule_id, sev in items:
        if rule_id not in worst or SEVERITY_RANK[sev] > SEVERITY_RANK[worst[rule_id]]:
            worst[rule_id] = sev

    score = max(0, 100 - sum(r["deductions"][s] for s in worst.values()))
    has_blocker = "blocker" in worst.values()
    if has_blocker:
        score = min(score, r["cap_if_blocker"])
    if mandatory_section_missing:
        score = min(score, r["cap_if_section_missing"])

    if score < r["needs_work_below"]:
        band = "needs-work"
    elif score >= r["ready_for_arb_from"] and not has_blocker:
        band = "ready-for-arb"
    else:
        band = "ready-for-peer-review"
    return {"readiness_score": score, "band": band, "has_blocker": has_blocker,
            "counts": {s: sum(1 for v in worst.values() if v == s) for s in SEVERITY_RANK}}
