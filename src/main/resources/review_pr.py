import base64
import os
import re
import sys
from pathlib import Path
import requests

COMMENT_MARKER = "<!-- arb-pre-review-bot -->"


def load_diagrams(adr_text: str, adr_file_path: str) -> tuple[str, list[dict]]:
    """Finds linked .svg, .png, or .jpg diagrams in the ADR and prepares them for the LLM."""
    base_dir = Path(adr_file_path).parent
    image_links = re.findall(r"!\[.*?\]\((.*?)\)", adr_text)

    svg_notes = []
    image_blocks = []

    for rel_path in image_links:
        clean_path = rel_path.split()[0].strip("\"'")
        full_path = (base_dir / clean_path).resolve()

        if not full_path.exists():
            svg_notes.append(f"\n[Warning: Referenced diagram not found at {rel_path}]")
            continue

        suffix = full_path.suffix.lower()
        if suffix == ".svg":
            svg_xml = full_path.read_text(encoding="utf-8", errors="ignore")
            svg_notes.append(f"\n\n--- Attached SVG Diagram ({rel_path}) ---\n{svg_xml}")
        elif suffix in {".png", ".jpg", ".jpeg"}:
            mime = "image/png" if suffix == ".png" else "image/jpeg"
            b64_data = base64.b64encode(full_path.read_bytes()).decode("utf-8")
            image_blocks.append({
                "type": "image_url",
                "image_url": {"url": f"data:{mime};base64,{b64_data}"},
            })

    return "".join(svg_notes), image_blocks


def call_llm(rubric: str, adr_text: str, image_blocks: list[dict]) -> str:
    """Makes a single multimodal LLM call to review the ADR against the skill rubric."""
    user_content = [{"type": "text", "text": f"Review this ADR:\n\n{adr_text}"}]
    user_content.extend(image_blocks)

    response = requests.post(
        os.environ.get("LLM_API_URL", "https://openai.com"),
        headers={
            "Authorization": f"Bearer {os.environ['LLM_API_KEY']}",
            "Content-Type": "application/json",
        },
        json={
            "model": os.environ.get("LLM_MODEL", "gpt-4o"),
            "messages": [
                {"role": "system", "content": rubric},
                {"role": "user", "content": user_content},
            ],
            "temperature": 0.2,
        },
        timeout=90,
    )
    response.raise_for_status()
    return response.json()["choices"][0]["message"]["content"]


def upsert_pr_comment(repo: str, pr_number: str, token: str, body: str) -> None:
    """Creates or updates a single bot comment on the PR to avoid comment spam."""
    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
    }
    comments_url = f"https://github.com{repo}/issues/{pr_number}/comments"

    existing = requests.get(comments_url, headers=headers, timeout=30)
    existing.raise_for_status()

    full_body = f"{COMMENT_MARKER}\n{body}"
    for comment in existing.json():
        if COMMENT_MARKER in comment.get("body", ""):
            patch_url = f"https://github.com{repo}/issues/comments/{comment['id']}"
            res = requests.patch(patch_url, headers=headers, json={"body": full_body}, timeout=30)
            res.raise_for_status()
            print(f"Updated existing ARB review comment #{comment['id']}")
            return

    res = requests.post(comments_url, headers=headers, json={"body": full_body}, timeout=30)
    res.raise_for_status()
    print("Posted new ARB review comment.")


def main() -> None:
    if len(sys.argv) < 2:
        raise ValueError("Usage: python scripts/review_adr.py <path-to-adr.md>")

    adr_path = sys.argv[1]
    skill_path = ".github/skills/arb-review-skill.md"

    rubric = Path(skill_path).read_text(encoding="utf-8")
    adr_text = Path(adr_path).read_text(encoding="utf-8")

    svg_context, image_blocks = load_diagrams(adr_text, adr_path)
    feedback = call_llm(rubric, adr_text + svg_context, image_blocks)

    report = f"## ARB Pre-Review Feedback (`{adr_path}`)\n\n{feedback}"

    if "GITHUB_REPOSITORY" in os.environ and "PR_NUMBER" in os.environ:
        upsert_pr_comment(
            repo=os.environ["GITHUB_REPOSITORY"],
            pr_number=os.environ["PR_NUMBER"],
            token=os.environ["GITHUB_TOKEN"],
            body=report,
        )
    else:
        print(report)


if __name__ == "__main__":
    main()
