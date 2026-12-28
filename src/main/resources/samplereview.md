import os
import sys
import requests

def main():
    adr_path = sys.argv[1]
    skill_path = ".github/skills/arb-review-skill.md"

    with open(skill_path, "r", encoding="utf-8") as f:
        rubric = f.read()

    with open(adr_path, "r", encoding="utf-8") as f:
        adr_content = f.read()

    # 1. Single LLM API call (OpenAI-compatible endpoint)
    llm_response = requests.post(
        "https://openai.com",
        headers={"Authorization": f"Bearer {os.environ['LLM_API_KEY']}"},
        json={
            "model": "gpt-4o-mini",
            "messages": [
                {"role": "system", "content": rubric},
                {"role": "user", "content": f"Review this ADR:\n\n{adr_content}"}
            ],
            "temperature": 0.2,
        },
        timeout=60,
    )
    llm_response.raise_for_status()
    feedback = llm_response.json()["choices"][0]["message"]["content"]

    # 2. Post feedback as a GitHub PR comment
    repo = os.environ["GITHUB_REPOSITORY"]
    pr_number = os.environ["PR_NUMBER"]
    gh_token = os.environ["GITHUB_TOKEN"]

    comment_body = f"### 🤖 ARB Pre-Review Feedback (`{adr_path}`)\n\n{feedback}"
    gh_response = requests.post(
        f"https://github.com{repo}/issues/{pr_number}/comments",
        headers={
            "Authorization": f"Bearer {gh_token}",
            "Accept": "application/vnd.github+json",
        },
        json={"body": comment_body},
        timeout=30,
    )
    gh_response.raise_for_status()
    print("Successfully posted ARB feedback to PR.")

if __name__ == "__main__":
    main()
