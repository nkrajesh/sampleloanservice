"""Deterministic (non-LLM) checks for a GSL design document.

Runs before the LLM review. Blocking failures fail the gate; results are also merged
into the readiness score (see score.py) and shown in the PR comment.

Usage:
  python check_doc.py --base-dir base --pr-dir pr --changed-files changed.txt \
      --head-ref "$HEAD_REF" --pr-title "$PR_TITLE" --secrets-outcome success \
      --out out/deterministic.json
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator

from common import HTML_COMMENT_RE, gh_output, load_config, split_front_matter, write_json

HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
NUMBERING_RE = re.compile(r"^\d+(\.\d+)*\.?\s+")
FENCE_RE = re.compile(r"^```(\w+)?")
ALLOWED_TAGS = r"br|sub|sup|b|i|u|em|strong|a|details|summary|code|kbd|p|div|span|img|hr|table|tr|td|th"
PLACEHOLDER_RE = re.compile(rf"<(?!/?(?:{ALLOWED_TAGS})\b)(?!!--)[^<>\n]{{1,80}}>|\bYYYY-MM-DD\b|\bTBD\b|\bTODO\b")
BARE_NA_RE = re.compile(r"^\s*(n/?a|not applicable)\s*\.?\s*$", re.IGNORECASE)


def check(cid: str, name: str, passed: bool, *, blocking: bool, severity: str, rule_id: str,
          details: str = "", lines: list[int] | None = None) -> dict[str, Any]:
    return {"id": cid, "name": name, "passed": passed, "blocking": blocking and not passed,
            "severity": None if passed else severity, "rule_id": rule_id,
            "details": details, "lines": (lines or [])[:10]}


def find_initiative(changed: list[str]) -> list[str]:
    folders = {p.split("/")[1] for p in changed if p.startswith("initiatives/") and p.count("/") >= 2}
    return sorted(folders)


def parse_sections(body: str, line_offset: int) -> list[dict[str, Any]]:
    """Split markdown body into heading sections, ignoring headings inside code fences."""
    sections: list[dict[str, Any]] = []
    in_fence = False
    current: dict[str, Any] | None = None
    for idx, line in enumerate(body.splitlines()):
        lineno = idx + line_offset
        if FENCE_RE.match(line.strip()):
            in_fence = not in_fence
        m = None if in_fence else HEADING_RE.match(line)
        if m:
            current = {"level": len(m.group(1)), "title": NUMBERING_RE.sub("", m.group(2)).strip(),
                       "line": lineno, "content": []}
            sections.append(current)
        elif current is not None:
            current["content"].append((lineno, line))
    return sections


def section_body(sections: list[dict[str, Any]], i: int) -> list[tuple[int, str]]:
    """Content of section i including its sub-sections."""
    lvl = sections[i]["level"]
    out = list(sections[i]["content"])
    for s in sections[i + 1:]:
        if s["level"] <= lvl:
            break
        out.append((s["line"], "#" * s["level"] + " " + s["title"]))
        out.extend(s["content"])
    return out


def meaningful_text(lines: list[tuple[int, str]]) -> str:
    text = HTML_COMMENT_RE.sub("", "\n".join(l for _, l in lines))
    text = PLACEHOLDER_RE.sub("", text)  # a section holding only <placeholders> counts as empty
    text = re.sub(r"```\w*", "", text)
    # Drop table separator rows and empty table cells
    text = re.sub(r"^\s*\|?[\s:|-]+\|?\s*$", "", text, flags=re.MULTILINE)
    text = re.sub(r"\|", " ", text)
    return text.strip()


def strip_comments_keep_lines(text: str) -> str:
    """Blank out HTML comments but keep line count so line numbers stay correct."""
    return HTML_COMMENT_RE.sub(lambda m: "\n" * m.group(0).count("\n"), text)


def validate_mermaid(doc_text: str, base_dir: Path) -> tuple[bool, list[str]]:
    mmdc = shutil.which("mmdc")
    blocks = re.findall(r"```mermaid\s*\n(.*?)```", doc_text, re.DOTALL)
    if not blocks:
        return True, []
    if not mmdc:
        return True, ["mmdc not installed – mermaid rendering skipped"]
    errors = []
    puppeteer_cfg = base_dir / ".github" / "gsl" / "puppeteer-config.json"
    with tempfile.TemporaryDirectory() as tmp:
        for n, block in enumerate(blocks, start=1):
            src, dst = Path(tmp) / f"d{n}.mmd", Path(tmp) / f"d{n}.svg"
            src.write_text(block, encoding="utf-8")
            res = subprocess.run([mmdc, "-q", "-p", str(puppeteer_cfg), "-i", str(src), "-o", str(dst)],
                                 capture_output=True, text=True, timeout=120)
            if res.returncode != 0:
                errors.append(f"Diagram #{n}: {(res.stderr or res.stdout).strip().splitlines()[-1:]}")
    return not errors, errors


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--base-dir", required=True, type=Path)
    ap.add_argument("--pr-dir", required=True, type=Path)
    ap.add_argument("--changed-files", required=True, type=Path)
    ap.add_argument("--head-ref", default="")
    ap.add_argument("--pr-title", default="")
    ap.add_argument("--secrets-outcome", default="success")
    ap.add_argument("--out", required=True, type=Path)
    args = ap.parse_args()

    cfg = load_config(args.base_dir)
    changed = [l.strip() for l in args.changed_files.read_text(encoding="utf-8").splitlines() if l.strip()]
    folders = find_initiative(changed)
    result: dict[str, Any] = {"has_doc": False, "checks": [], "mandatory_section_missing": False}

    if not folders:
        write_json(args.out, result)
        gh_output("has_doc", "false")
        print("No initiative documents changed – nothing to review.")
        return 0

    checks = result["checks"]
    checks.append(check("single_initiative", "One initiative per PR", len(folders) == 1,
                        blocking=True, severity="major", rule_id="GEN-05",
                        details=f"Changed initiatives: {', '.join(folders)}"))
    folder = folders[0]
    init_dir = args.pr_dir / "initiatives" / folder
    doc_path = init_dir / "gsl-design.md"
    if not doc_path.exists() and (init_dir / "self-certify.md").exists():
        doc_path = init_dir / "self-certify.md"
    rel_doc = doc_path.relative_to(args.pr_dir).as_posix()
    result.update({"initiative_folder": folder, "doc_path": rel_doc})

    if not doc_path.exists():
        checks.append(check("doc_exists", "Design document present", False, blocking=True,
                            severity="blocker", rule_id="GEN-01",
                            details=f"Expected initiatives/{folder}/gsl-design.md"))
        result["has_doc"] = True
        result["mandatory_section_missing"] = True
        write_json(args.out, result)
        gh_output("has_doc", "true")
        gh_output("blocking", "true")
        return 0

    result["has_doc"] = True
    text = doc_path.read_text(encoding="utf-8")
    fm, body, body_start = split_front_matter(text)
    result["front_matter"] = fm if isinstance(fm, dict) else None
    is_self_cert = doc_path.name == "self-certify.md"
    result["doc_type"] = "self-certify" if is_self_cert else "gsl-design"

    # 1. Secrets scan (result passed in from workflow step) -------------------------------
    checks.append(check("secrets", "Secrets scan", args.secrets_outcome == "success", blocking=True,
                        severity="blocker", rule_id="SEC-05",
                        details="" if args.secrets_outcome == "success"
                        else "Possible secret detected. Remove it and rotate the credential. LLM review skipped."))

    # 2. Front matter schema ---------------------------------------------------------------
    if not is_self_cert:
        schema = json.loads(
            (args.base_dir / "schemas" / "gsl-frontmatter.schema.json").read_text(encoding="utf-8"))
        if not isinstance(fm, dict):
            errs = ["Front matter missing or not valid YAML"]
        else:
            errs = [f"{'/'.join(map(str, e.absolute_path)) or '(root)'}: {e.message}"
                    for e in sorted(Draft202012Validator(schema).iter_errors(fm), key=str)]
        checks.append(check("front_matter", "Front matter schema", not errs, blocking=True,
                            severity="major", rule_id="GEN-05", details="; ".join(errs[:8])))

    # 3. ARB ID consistency ----------------------------------------------------------------
    arb_id = (fm or {}).get("arb_id", "") if isinstance(fm, dict) else ""
    result["arb_id"] = arb_id
    id_ok = bool(arb_id) and folder.startswith(f"{arb_id}-") and (
        arb_id in args.head_ref or arb_id in args.pr_title)
    checks.append(check("arb_id", "ARB ID matches folder, branch/PR title", id_ok, blocking=True,
                        severity="major", rule_id="GEN-05",
                        details=f"front matter={arb_id or '-'}, folder={folder}, branch={args.head_ref}"))

    # 4. Placeholders ----------------------------------------------------------------------
    scan_text = strip_comments_keep_lines(body)
    ph_lines = [i + body_start for i, l in enumerate(scan_text.splitlines()) if PLACEHOLDER_RE.search(l)]
    # Many placeholders = template not filled in -> blocker; a few leftovers -> major
    checks.append(check("placeholders", "No template placeholders / TBD / TODO", not ph_lines,
                        blocking=True, severity="blocker" if len(ph_lines) >= 10 else "major",
                        rule_id="GEN-02",
                        details=f"{len(ph_lines)} line(s) with placeholders", lines=ph_lines))

    sections = parse_sections(body, body_start)

    if not is_self_cert:
        # 5. Mandatory sections present and not empty ---------------------------------------
        missing, empty = [], []
        found_idx: dict[str, int] = {}
        for req in cfg["required_sections"]:
            idx = next((i for i, s in enumerate(sections)
                        if s["level"] == req["level"] and re.search(req["match"], s["title"], re.I)), None)
            if idx is None:
                missing.append(req["id"])
                continue
            found_idx[req["id"]] = idx
            if not meaningful_text(section_body(sections, idx)):
                empty.append(req["id"])
        result["mandatory_section_missing"] = bool(missing)
        checks.append(check("sections_present", "Mandatory sections present", not missing, blocking=True,
                            severity="blocker", rule_id="GEN-01", details=", ".join(missing)))
        checks.append(check("sections_not_empty", "Mandatory sections have content", not empty,
                            blocking=True, severity="major", rule_id="GEN-01", details=", ".join(empty),
                            lines=[sections[found_idx[s]]["line"] for s in empty]))

        # 6. Bare "N/A" without justification ------------------------------------------------
        na_lines = [ln for s in sections for ln, l in s["content"] if BARE_NA_RE.match(l)]
        checks.append(check("na_justified", "'Not applicable' has a justification", not na_lines,
                            blocking=True, severity="major", rule_id="GEN-01", lines=na_lines,
                            details="Write 'Not applicable – <reason>'"))

        # 7. Diagrams present in logical / physical sections ---------------------------------
        no_diagram = []
        for sid in cfg.get("diagram_sections", []):
            if sid in found_idx:
                content = "\n".join(l for _, l in section_body(sections, found_idx[sid]))
                if not re.search(r"```(mermaid|plantuml|puml)|\]\((\./)?diagrams/", content):
                    no_diagram.append(sid)
        checks.append(check("diagrams_present", "C4 diagrams present", not no_diagram, blocking=True,
                            severity="major", rule_id="LOG-01", details=", ".join(no_diagram)))

        # 8. Approval history not pre-filled -------------------------------------------------
        status = (fm or {}).get("status") if isinstance(fm, dict) else None
        prefilled = []
        if "approval" in found_idx and status in (None, "draft", "in-review"):
            prefilled = [ln for ln, l in sections[found_idx["approval"]]["content"]
                         if l.strip().startswith("|") and re.search(r"\bapproved\b", l, re.I)
                         and not re.search(r"\bDecision\b", l)]
        checks.append(check("approval_not_prefilled", "Approval history not pre-filled", not prefilled,
                            blocking=True, severity="major", rule_id="HIS-02", lines=prefilled))

        # 9. Approved status requires a decision record --------------------------------------
        if status in ("approved", "approved-with-conditions"):
            dr = init_dir / "decision-record.md"
            dr_fm = split_front_matter(dr.read_text(encoding="utf-8"))[0] if dr.exists() else None
            ok = isinstance(dr_fm, dict) and dr_fm.get("decision") == status
            checks.append(check("status_matches_decision", "Approved status matches decision record", ok,
                                blocking=True, severity="major", rule_id="HIS-02",
                                details="Only the ARB decision record can set an approved status."))

        # 10. Mermaid diagrams render --------------------------------------------------------
        ok, errs = validate_mermaid(text, args.base_dir)
        checks.append(check("mermaid_render", "Mermaid diagrams render", ok, blocking=True,
                            severity="major", rule_id="LOG-01", details="; ".join(errs)))
    else:
        # Tier 0: any "No" answer in the checklist tables fails
        no_lines = [ln for s in sections for ln, l in s["content"]
                    if l.strip().startswith("|") and re.search(r"\|\s*No\s*\|", l)]
        checks.append(check("self_cert_all_yes", "Self-certification: all checks answered Yes", not no_lines,
                            blocking=True, severity="blocker", rule_id="GEN-01", lines=no_lines,
                            details="Any 'No' means the initiative must be re-triaged to Tier 1."))

    blocking = any(c["blocking"] for c in checks)
    write_json(args.out, result)
    gh_output("has_doc", "true")
    gh_output("blocking", str(blocking).lower())
    gh_output("secrets_ok", str(args.secrets_outcome == "success").lower())
    for c in checks:
        print(f"[{'PASS' if c['passed'] else ('FAIL' if c['blocking'] else 'WARN')}] {c['name']} {c['details']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
