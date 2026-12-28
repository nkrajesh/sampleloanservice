# Architecture Review Board (ARB) — Operating Guide

Welcome to our **Shift-Left Architecture Review Board (ARB)** process. This guide explains when an ARB review is required, how to submit an Architecture Decision Record (ADR) in Git, and how reviews and approvals work.

---

## 1. When Is an ARB Review Required?

Not every change needs an ARB review. Use the table below to check whether your initiative is in scope:

| Triggers ARB (Submit ADR Before Release) | Skips ARB (Standard Team Delivery) |
| :--- | :--- |
| New microservice, database, or message queue | Routine bug fixes, patches, and dependency updates |
| New external vendor, SaaS, or third-party API | Minor UI, copy, or business-logic changes |
| New or modified **PCI-DSS, SOX, or Restricted PII** data flows | Scaling or config tweaks within approved NFR bounds |
| Changes to IAM models, authentication, or VPC/network boundaries | Emergency hotfixes *(covered by post-incident review)* |
| Multi-region expansion or significant monthly AWS cost increases | Internal prototypes/spikes with no production data |

> **Unsure?** Tag `@enterprise-architects` on a draft PR for a quick 5-minute scope check.

---

## 2. Step-by-Step Submission & Approval Workflow

### Step 1: Draft Your ADR in Git
1. Copy [`ADR-TEMPLATE.md`](./ADR-TEMPLATE.md) into `/docs/adr/` using a temporary draft name:
   `docs/adr/ARB-DRAFT-<short-title>.md`
2. Complete all **9 mandatory sections** (System Overview, C1/C2 Logical Diagrams, C4 Physical AWS Topology, Infrastructure Sizing & Cost, 20-Factor Checklist, Cybersecurity MoSCoW/PCI/SOX, Tiered NFRs, Alternatives, and Operational Readiness).
   * **Diagrams:** Use the built-in Mermaid starter blocks, or place `.svg` / `.png` exports in `/docs/adr/assets/`.
3. Open a **Pull Request** in GitHub.
   * **Get Your ARB ID:** Use your GitHub PR number as your official ARB ID (e.g., PR `#1042` = **`ARB-1042`**) and rename your file to `ARB-1042-<short-title>.md`.
   * **Automated Pre-Review:** Within ~30 seconds, the ARB bot will comment on your PR with any missing *Must Have* items. Fix any blockers before booking your review slot.

### Step 2: Request Your ARB Slot (3-Business-Day Rule)
At least **3 business days before** the weekly ARB session:
1. Submit a manual ARB intake request (via the ARB intake board/calendar invite) with:
   * Link to your **GitHub PR**
   * **Target Production Release Date**
   * **Compliance Scope** (`PCI-DSS`, `SOX`, `PII`, or `None`)
2. *Note:* Incomplete ADRs or missing C4 diagrams will be deferred 48 hours prior to the meeting so SME time stays focused on architecture.

### Step 3: The 30-Minute Live ARB Session
* **Core SME Panel:** Enterprise Architect (Chair), Cybersecurity Architect, and Data/Cloud Architect *(plus Compliance Officer if PCI/SOX applies)*.
* **Agenda (No Slide Decks — We Read the ADR):**
  * **0–5 min:** Business problem & scope summary
  * **5–15 min:** Walkthrough of C1/C2/C4 diagrams, AWS topology, alternatives, and NFRs
  * **15–25 min:** Security, PCI/SOX, and Data deep-dive
  * **25–30 min:** Formal decision and MoSCoW conditions recorded in the ADR

### Step 4: Post-ARB Sign-Off & Release Gate
Every review ends with one of the following outcomes tracked directly in your GitHub PR:

* **Approved:** The Enterprise Architect and Security Architect click **Approve & Merge** on your PR. Merging notifies the PO/team and clears the design for production release.
* **Conditionally Approved (MoSCoW):**
  * **Must Have (Release Blockers):** Keep the PR open. Update the ADR (and the *Conditions & Resolution Log* table at the bottom), push your commit, and tag the SME who raised the comment. Once the SME approves the PR, the Lead EA merges it.
  * **Should Have (Post-Launch SLA):** Merge the PR and track follow-up tasks in your team's Jira backlog within 30–90 days.
* **Deferred:** Major rework needed; update the ADR and re-book a future slot.
* **Executive Override (Emergency Path):** For critical production hotfixes or urgent deadlines, the **Chief Architect or Lead EA** can approve and merge the PR directly with a documented override justification and post-release review date.

---

## 3. Roles & Approval Authority

| Role | Responsibility |
| :--- | :--- |
| **Presenting Tech Lead / Architect** | Authors the ADR, resolves AI pre-review feedback, presents at ARB, and closes *Must Have* conditions. |
| **Enterprise Architect (Chair)** | Facilitates the 30-min session, validates NFRs/alternatives/cost, and executes final PR merge. |
| **Cybersecurity Architect** | Reviews threat model, encryption, network isolation, and PCI/SOX *Must Have* controls. |
| **Data / Cloud Architect** | Validates database architecture, sizing, AWS regional/AZ resilience, and operational readiness. |
| **Chief Architect / Lead EA** | Holds executive override authority for urgent releases and tie-breaking escalations. |
