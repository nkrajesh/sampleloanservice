"""Publish GSL review results to GitHub, JIRA and Teams, and enforce the readiness gate.

Modes:
  fetch-previous  Read the previous review stored in the PR summary comment -> --out JSON
  publish         Upsert PR summary comment, labels, inline comments, reviewers; notify JIRA/Teams
  gate            Exit 1 if blocking deterministic failures, or the review band is needs-work

Env (GitHub): GITHUB_TOKEN, GITHUB_REPOSITORY, PR_NUMBER, HEAD_SHA, GITHUB_SERVER_URL, GITHUB_RUN_ID
Env (optional JIRA): JIRA_BASE_URL, JIRA_USER_EMAIL, JIRA_API_TOKEN, JIRA_READINESS_FIELD_ID
Env (optional Teams): TEAMS_WEBHOOK_URL  (Teams "Workflows" incoming webhook)
"""
from __future__ import annotations

import argparse
import base64
import datetime as dt
import json
import os
import re
import sys
from pathlib import Path
from typing import Any

import requests

from common import load_config, load_json, write_json

MARKER = "<!-- gsl-review-marker -->"
DATA_RE = re.compile(r"<!-- gsl-review-data:([A-Za-z0-9+/=]+) -->")
SEV_ICON = {"blocker": "🛑", "major": "🔴", "minor": "🟡", "info": "🔵"}
BAND_TEXT = {"needs-work": "Needs work", "ready-for-peer-review": "Ready for peer review",
             "ready-for-arb": "Ready for ARB"}
API = "https://api.github.com"


# ── GitHub helpers ────────────────────────────────────────────────────────────────────────
def gh(method: str, path: str, token: str | None = None, **kw) -> requests.Response:
    r = requests.request(method, f"{API}{path}", timeout=30, headers={
        "Authorization": f"Bearer {token or os.environ['GITHUB_TOKEN']}",
        "Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28"}, **kw)
    return r


def repo() -> str:
    return os.environ["GITHUB_REPOSITORY"]


def pr_number() -> int:
    return int(os.environ["PR_NUMBER"])


def find_summary_comment() -> dict[str, Any] | None:
    page = 1
    while True:
        r = gh("GET", f"/repos/{repo()}/issues/{pr_number()}/comments", params={"per_page": 100, "page": page})
        r.raise_for_status()
        items = r.json()
        for c in items:
            if MARKER in (c.get("body") or ""):
                return c
        if len(items) < 100:
            return None
        page += 1


def decode_data(body: str) -> dict[str, Any] | None:
    m = DATA_RE.search(body or "")
    if not m:
        return None
    try:
        return json.loads(base64.b64decode(m.group(1)).decode("utf-8"))
    except Exception:  # noqa: BLE001
        return None


def right_side_lines(path: str) -> set[int]:
    """Lines of `path` that appear on the right side of the PR diff (valid for inline comments)."""
    lines: set[int] = set()
    page = 1
    while True:
        r = gh("GET", f"/repos/{repo()}/pulls/{pr_number()}/files", params={"per_page": 100, "page": page})
        r.raise_for_status()
        files = r.json()
        for f in files:
            if f["filename"] != path or "patch" not in f:
                continue
            cur = 0
            for line in f["patch"].splitlines():
                m = re.match(r"^@@ -\d+(?:,\d+)? \+(\d+)(?:,\d+)? @@", line)
                if m:
                    cur = int(m.group(1))
                elif line.startswith("+") or line.startswith(" "):
                    lines.add(cur)
                    cur += 1
        if len(files) < 100:
            return lines
        page += 1


# ── Comment rendering ─────────────────────────────────────────────────────────────────────
def esc(s: Any) -> str:
    return str(s or "").replace("|", "\\|").replace("\n", " ")


def render(det: dict, llm: dict, prev: dict | None) -> tuple[str, dict]:
    review = llm.get("review") or {}
    sc = llm["score"]
    fm = det.get("front_matter") or {}
    ok = llm["status"] == "ok"
    run_url = f"{os.environ.get('GITHUB_SERVER_URL', 'https://github.com')}/{repo()}/actions/runs/{os.environ.get('GITHUB_RUN_ID', '')}"

    out = [MARKER, f"## 🤖 GSL Automated Review – {det.get('arb_id') or det.get('initiative_folder', '')}", ""]
    if ok:
        out.append(f"**Readiness:** `{sc['readiness_score']}/100` · **{BAND_TEXT[sc['band']]}** · Tier {fm.get('tier', '?')}")
        if prev and prev.get("score") is not None:
            delta = sc["readiness_score"] - prev["score"]
            out[-1] += f" · {'▲' if delta >= 0 else '▼'} {abs(delta)} since last review"
        out += ["", review.get("summary", "")]
    else:
        out += [f"> ⚠️ **AI review not available:** {llm.get('message')}",
                "> Deterministic checks below still apply. A human reviewer must review this document."]

    out += ["", "### Automated checks", "", "| Check | Result | Details |", "|---|---|---|"]
    for c in det.get("checks", []):
        res = "✅ Pass" if c["passed"] else ("❌ Fail" if c["blocking"] else "⚠️ Warn")
        details = esc(c["details"]) + (f" (lines {', '.join(map(str, c['lines']))})" if c["lines"] else "")
        out.append(f"| {esc(c['name'])} | {res} | {details} |")

    findings = review.get("findings", [])
    if ok:
        out += ["", f"### Findings ({len(findings)})", ""]
        if findings:
            out += ["| ID | Severity | Rule | Section | Issue | Recommendation |", "|---|---|---|---|---|---|"]
            for f in findings:
                line = f" (L{f['line_hint']})" if f.get("line_hint") else ""
                out.append(f"| {f['id']} | {SEV_ICON[f['severity']]} {f['severity']} | `{f['rule_id']}` | "
                           f"{esc(f['section'])}{line} | {esc(f['issue'])} | {esc(f['recommendation'])} |")
        else:
            out.append("No findings. 🎉")
        if review.get("resolved_findings"):
            out += ["", "### ✅ Resolved since last review", "",
                    ", ".join(f"`{r}`" for r in review["resolved_findings"])]
        if review.get("strengths"):
            out += ["", "### 👍 Strengths", ""] + [f"- {esc(s)}" for s in review["strengths"]]
        ms = review.get("moscow_suggestions", {})
        out += ["", "<details><summary><b>Draft MoSCoW conditions and questions for the ARB</b></summary>", ""]
        for key, label in (("must", "Must"), ("should", "Should"), ("could", "Could"), ("wont", "Won't")):
            for item in ms.get(key, []):
                out.append(f"- **{label}:** {esc(item)}")
        if review.get("questions_for_arb"):
            out += ["", "**Questions for the ARB**", ""] + [f"1. {esc(q)}" for q in review["questions_for_arb"]]
        out += ["", "</details>"]

    out += ["", "---",
            f"<sub>Advisory AI feedback – humans make ARB decisions. Model `{llm.get('model')}` · rules "
            f"v{llm.get('rules_version')} (`{str(llm.get('rules_sha', ''))[:7]}`) · "
            f"{dt.datetime.now(dt.timezone.utc):%Y-%m-%d %H:%M} UTC · [run]({run_url})<br>"
            "Commands: <code>/gsl recheck</code> re-runs the review.</sub>"]

    data = {"score": sc["readiness_score"] if ok else None, "band": sc["band"] if ok else None,
            "status": llm["status"],
            "findings": [{k: f.get(k) for k in ("rule_id", "severity", "section", "issue")} for f in findings],
            "requested_reviewers": (prev or {}).get("requested_reviewers", False),
            "inline_posted": (prev or {}).get("inline_posted", [])}
    return "\n".join(out), data


# ── Actions ───────────────────────────────────────────────────────────────────────────────
def set_labels(cfg: dict, llm: dict, findings: list[dict]) -> None:
    labels = cfg["labels"]
    band_labels = [labels["needs-work"], labels["ready-for-peer-review"], labels["ready-for-arb"], labels["manual-review"]]
    want: list[str] = []
    if llm["status"] == "ok":
        band = llm["score"]["band"]
        want.append(labels[band])
        if band == "ready-for-arb":
            want.append(labels["ready-for-peer-review"])
    elif llm["status"] in ("error", "manual-review"):
        want.append(labels["manual-review"])
    domains = sorted({f["domain"] for f in findings if f["severity"] in ("blocker", "major") and f["domain"] != "general"})
    want += [labels["domain_prefix"] + d for d in domains]

    r = gh("GET", f"/repos/{repo()}/issues/{pr_number()}/labels")
    current = {l["name"] for l in r.json()} if r.ok else set()
    for name in current:
        if (name in band_labels or name.startswith(labels["domain_prefix"])) and name not in want:
            gh("DELETE", f"/repos/{repo()}/issues/{pr_number()}/labels/{requests.utils.quote(name, safe='')}")
    if want:
        gh("POST", f"/repos/{repo()}/issues/{pr_number()}/labels", json={"labels": want})


def post_inline(det: dict, findings: list[dict], already: list[str]) -> list[str]:
    new = [f for f in findings if f["severity"] in ("blocker", "major") and f.get("line_hint")
           and f"{f['rule_id']}:{f['line_hint']}" not in already]
    if not new:
        return already
    valid = right_side_lines(det["doc_path"])
    # Only lines that are part of the PR diff can take inline comments; the rest stay in the summary.
    posted = [f for f in new if f["line_hint"] in valid][:10]
    if not posted:
        return already
    comments = [{"path": det["doc_path"], "line": f["line_hint"], "side": "RIGHT",
                 "body": f"{SEV_ICON[f['severity']]} **{f['severity'].upper()} `{f['rule_id']}`** – {f['issue']}\n\n"
                         f"**Recommendation:** {f['recommendation']}"} for f in posted]
    r = gh("POST", f"/repos/{repo()}/pulls/{pr_number()}/reviews",
           json={"commit_id": os.environ["HEAD_SHA"], "event": "COMMENT",
                 "body": "GSL automated review – inline findings (advisory).", "comments": comments})
    if not r.ok:
        print(f"Inline comments not posted: {r.status_code} {r.text[:200]}", file=sys.stderr)
        return already
    return already + [f"{f['rule_id']}:{f['line_hint']}" for f in posted]


def request_reviewers(cfg: dict, det: dict, findings: list[dict]) -> bool:
    rv = cfg["reviewers"]
    fm = det.get("front_matter") or {}
    domains = set(rv.get("by_tier", {}).get(str(fm.get("tier")), []))
    for field, mapping in rv.get("by_front_matter", {}).items():
        val = str(fm.get(field)).lower()
        for key, ds in mapping.items():
            if str(key).lower() == val:
                domains.update(ds)
    domains.update(f["domain"] for f in findings if f["severity"] in ("blocker", "major"))
    teams = set(rv.get("always", [])) | {rv["by_domain"][d] for d in domains if d in rv["by_domain"]}
    # GITHUB_TOKEN cannot request *team* reviewers; use a GitHub App / bot token with org read access.
    token = os.environ.get("GSL_REVIEWER_TOKEN")
    if not token:
        print("GSL_REVIEWER_TOKEN not set – skipping team reviewer request.", file=sys.stderr)
        return False
    r = gh("POST", f"/repos/{repo()}/pulls/{pr_number()}/requested_reviewers", token=token,
           json={"team_reviewers": sorted(teams)})
    if not r.ok:
        print(f"Reviewer request failed: {r.status_code} {r.text[:200]}", file=sys.stderr)
    return r.ok


def notify_jira(det: dict, llm: dict, pr_url: str) -> None:
    base, user, token = (os.environ.get(k) for k in ("JIRA_BASE_URL", "JIRA_USER_EMAIL", "JIRA_API_TOKEN"))
    key = det.get("arb_id")
    if not (base and user and token and key):
        return
    sc = llm["score"]
    text = (f"GSL automated review: readiness {sc['readiness_score']}/100 – {BAND_TEXT[sc['band']]}.\n"
            f"Blockers: {sc['counts']['blocker']}, majors: {sc['counts']['major']}.\nPR: {pr_url}")
    auth = (user, token)
    r = requests.post(f"{base}/rest/api/2/issue/{key}/comment", json={"body": text}, auth=auth, timeout=30)
    if not r.ok:
        print(f"JIRA comment failed: {r.status_code}", file=sys.stderr)
    field = os.environ.get("JIRA_READINESS_FIELD_ID")
    if field:
        requests.put(f"{base}/rest/api/2/issue/{key}", auth=auth, timeout=30,
                     json={"fields": {field: sc["readiness_score"]}})


def notify_teams(det: dict, llm: dict, pr_url: str) -> None:
    url = os.environ.get("TEAMS_WEBHOOK_URL")
    if not url:
        return
    sc = llm["score"]
    card = {
        "type": "AdaptiveCard", "$schema": "http://adaptivecards.io/schemas/adaptive-card.json", "version": "1.4",
        "body": [
            {"type": "TextBlock", "size": "Medium", "weight": "Bolder",
             "text": f"GSL review – {det.get('arb_id')}: {BAND_TEXT[sc['band']]}"},
            {"type": "FactSet", "facts": [
                {"title": "Readiness", "value": f"{sc['readiness_score']}/100"},
                {"title": "Blockers / Majors", "value": f"{sc['counts']['blocker']} / {sc['counts']['major']}"},
                {"title": "Tier", "value": str((det.get('front_matter') or {}).get('tier', '?'))}]},
            {"type": "TextBlock", "wrap": True, "text": (llm.get("review") or {}).get("summary", "")}],
        "actions": [{"type": "Action.OpenUrl", "title": "Open PR", "url": pr_url}]}
    r = requests.post(url, timeout=30, json={"type": "message", "attachments": [
        {"contentType": "application/vnd.microsoft.card.adaptive", "content": card}]})
    if not r.ok:
        print(f"Teams notification failed: {r.status_code}", file=sys.stderr)


# ── Modes ─────────────────────────────────────────────────────────────────────────────────
def mode_fetch_previous(out: Path) -> int:
    c = find_summary_comment()
    data = decode_data(c["body"]) if c else None
    if data:
        write_json(out, data)
    print("Previous review found." if data else "No previous review.")
    return 0


def mode_publish(base_dir: Path, det_path: Path, llm_path: Path) -> int:
    cfg = load_config(base_dir)
    det, llm = load_json(det_path), load_json(llm_path)
    if not det.get("has_doc"):
        return 0
    existing = find_summary_comment()
    prev = decode_data(existing["body"]) if existing else None
    body, data = render(det, llm, prev)
    findings = (llm.get("review") or {}).get("findings", [])
    pr_url = f"https://github.com/{repo()}/pull/{pr_number()}"

    set_labels(cfg, llm, findings)
    if llm["status"] == "ok":
        data["inline_posted"] = post_inline(det, findings, data["inline_posted"])
        band = llm["score"]["band"]
        if band != "needs-work" and not data["requested_reviewers"]:
            data["requested_reviewers"] = request_reviewers(cfg, det, findings)
        if not prev or prev.get("band") != band:
            notify_jira(det, llm, pr_url)
            notify_teams(det, llm, pr_url)

    encoded = base64.b64encode(json.dumps(data, separators=(",", ":")).encode()).decode()
    full = f"{body}\n<!-- gsl-review-data:{encoded} -->"
    if len(full) > 65000:  # GitHub comment limit is 65,536 chars
        full = body[:60000] + "\n\n_(truncated – see workflow run for the full review)_\n" \
               + f"<!-- gsl-review-data:{encoded} -->"
    if existing:
        gh("PATCH", f"/repos/{repo()}/issues/comments/{existing['id']}", json={"body": full}).raise_for_status()
    else:
        gh("POST", f"/repos/{repo()}/issues/{pr_number()}/comments", json={"body": full}).raise_for_status()
    return 0


def set_status(state: str, description: str) -> None:
    """Commit status on the PR head, so /gsl recheck (issue_comment) also updates the required check."""
    run_url = f"{os.environ.get('GITHUB_SERVER_URL', 'https://github.com')}/{repo()}/actions/runs/{os.environ.get('GITHUB_RUN_ID', '')}"
    gh("POST", f"/repos/{repo()}/statuses/{os.environ['HEAD_SHA']}",
       json={"state": state, "context": "gsl/readiness-gate", "description": description[:140], "target_url": run_url})


def mode_gate(det_path: Path, llm_path: Path) -> int:
    det, llm = load_json(det_path), load_json(llm_path)
    if not det.get("has_doc"):
        set_status("success", "No GSL design document changed")
        print("No design document changed – gate passes.")
        return 0
    failed = [c["name"] for c in det["checks"] if c["blocking"]]
    if failed:
        set_status("failure", f"Blocking checks failed: {', '.join(failed)}")
        print(f"::error::GSL gate failed – blocking checks: {', '.join(failed)}")
        return 1
    if llm["status"] == "ok" and llm["score"]["band"] == "needs-work":
        set_status("failure", f"Readiness {llm['score']['readiness_score']}/100 – needs work")
        print(f"::error::GSL gate failed – readiness {llm['score']['readiness_score']}/100 (needs work)")
        return 1
    if llm["status"] != "ok":
        set_status("success", "Deterministic checks passed; AI review unavailable – manual review")
        print(f"::warning::AI review unavailable ({llm.get('message')}) – gate passed on deterministic checks only.")
        return 0
    set_status("success", f"Readiness {llm['score']['readiness_score']}/100 – {BAND_TEXT[llm['score']['band']]}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["fetch-previous", "publish", "gate"])
    ap.add_argument("--base-dir", type=Path, default=Path("base"))
    ap.add_argument("--deterministic", type=Path, default=Path("out/deterministic.json"))
    ap.add_argument("--llm", type=Path, default=Path("out/llm.json"))
    ap.add_argument("--out", type=Path, default=Path("out/previous.json"))
    a = ap.parse_args()
    if a.mode == "fetch-previous":
        return mode_fetch_previous(a.out)
    if a.mode == "publish":
        return mode_publish(a.base_dir, a.deterministic, a.llm)
    return mode_gate(a.deterministic, a.llm)


if __name__ == "__main__":
    raise SystemExit(main())
