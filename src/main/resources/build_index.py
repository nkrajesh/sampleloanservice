from pathlib import Path
import re

APPROVED_DIR = Path("docs/approved")
INDEX_FILE = Path("docs/INDEX.md")


def parse_frontmatter(md_text: str) -> dict[str, str]:
    """Extracts simple key: value pairs from YAML frontmatter at the top of an ADR."""
    match = re.match(r"^---\s*\n(.*?)\n---", md_text, re.DOTALL)
    if not match:
        return {}

    metadata: dict[str, str] = {}
    for line in match.group(1).splitlines():
        line = line.split("#", 1)[0].strip()
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        metadata[key.strip()] = value.strip().strip('"').strip("'")
    return metadata


def build_index() -> None:
    APPROVED_DIR.mkdir(parents=True, exist_ok=True)
    rows: list[str] = []

    for adr_file in sorted(APPROVED_DIR.glob("*.md")):
        text = adr_file.read_text(encoding="utf-8")
        meta = parse_frontmatter(text)

        arb_id = meta.get("arb_id", adr_file.stem.split("-")[0])
        title = meta.get("title", adr_file.stem)
        domain = meta.get("domain", "General")
        tier = meta.get("service_tier", "N/A")
        compliance = meta.get("compliance_scope", "None")
        status = meta.get("status", "Approved")
        release_date = meta.get("target_release_date", "")

        rel_link = f"approved/{adr_file.name}"
        rows.append(
            f"| [{arb_id}]({rel_link}) | {title} | {domain} | {tier} | {compliance} | {status} | {release_date} |"
        )

    header = """# Enterprise Architecture Decision Catalog

> **How to Use This Catalog:** Browse all approved and conditionally approved Architecture Decision Records (ADRs) below. Use `Cmd+F` / `Ctrl+F` in your browser or GitHub's repository search bar to filter by domain, service tier, AWS service, or compliance scope (`PCI-DSS`, `SOX`).

| ARB ID | Architecture Title | Domain | Tier | Compliance | Status | Release / Approval Date |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
"""

    if rows:
        content = header + "\n".join(rows) + "\n"
    else:
        content = (
            header
            + "| *No approved ADRs yet* | *Merge an ADR into `docs/approved/` to populate* | - | - | - | - | - |\n"
        )

    INDEX_FILE.write_text(content, encoding="utf-8")
    print(f"Updated {INDEX_FILE} with {len(rows)} ADR(s).")


if __name__ == "__main__":
    build_index()
