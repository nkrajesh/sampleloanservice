# Governance Shift-Left (GSL) Process

> **Document owner:** Enterprise Architecture / ARB Secretariat
> **Status:** Draft v0.1
> **Last updated:** 2026-12-29
> **Location:** `docs/gsl-process.md` (this repo is the source of truth)

---

## Contents

1. [Purpose and Scope](#1-purpose-and-scope)
2. [Guiding Principles](#2-guiding-principles)
3. [Roles and Responsibilities (RACI)](#3-roles-and-responsibilities-raci)
4. [End-to-End Process Overview](#4-end-to-end-process-overview)
5. [Stage Details](#5-stage-details)
   - [Stage 1: Initiative Intake (JIRA)](#stage-1-initiative-intake-jira)
   - [Stage 2: Triage and ARB Determination](#stage-2-triage-and-arb-determination)
   - [Stage 3: Design Authoring (GSL Template in Git)](#stage-3-design-authoring-gsl-template-in-git)
   - [Stage 4: Pull Request and Automated AI Review](#stage-4-pull-request-and-automated-ai-review)
   - [Stage 5: Collaborative Peer Review (Teams)](#stage-5-collaborative-peer-review-teams)
   - [Stage 6: ARB Meeting](#stage-6-arb-meeting)
   - [Stage 7: Decision, Record and Close-out](#stage-7-decision-record-and-close-out)
   - [Stage 8: Condition Tracking and Follow-up](#stage-8-condition-tracking-and-follow-up)
6. [Automation and Integration Architecture](#6-automation-and-integration-architecture)
7. [SLAs, Reminders and Escalations](#7-slas-reminders-and-escalations)
8. [Repository Structure](#8-repository-structure)
9. [AI Usage Guardrails](#9-ai-usage-guardrails)
10. [Metrics and Continuous Improvement](#10-metrics-and-continuous-improvement)
11. [Further Automation Opportunities](#11-further-automation-opportunities)
12. [Open Decisions](#12-open-decisions)
13. [Glossary](#13-glossary)

---

## 1. Purpose and Scope

### 1.1 Purpose
Governance Shift-Left (GSL) moves architecture governance **earlier** in the delivery
lifecycle. Instead of the Architecture Review Board (ARB) being a late-stage gate that
finds problems when change is expensive, GSL:

- Lets Subject Matter Experts (SMEs) bring initiatives to the ARB using a **standard,
  version-controlled markdown template**.
- Gives SMEs **instant, automated feedback** (rules + LLM) on every pull request, so most
  issues are fixed *before* a human reviewer looks at the design.
- Uses **Microsoft Teams** for collaboration, meetings, notes and reminders.
- Uses **JIRA** for intake, triage and tracking, with automated ARB ticket creation.
- Stores every decision, minute and ADR in **Git** as the auditable system of record.

### 1.2 In scope
- New applications, platforms and major integrations.
- Significant changes to existing systems (hosting, data classification, security posture,
  new vendors, new technology outside the approved tech radar).
- Decommissioning that affects other systems.

### 1.3 Out of scope
- Routine BAU changes covered by standard change management.
- Changes that fully conform to an approved reference architecture/pattern (these use
  the **self-certify** path — see [Stage 2](#stage-2-triage-and-arb-determination)).

---

## 2. Guiding Principles

| # | Principle | What it means in practice |
|---|-----------|---------------------------|
| P1 | **Early and often** | Engage at idea/discovery, not just before go-live. |
| P2 | **Docs-as-code** | Designs live in Git, reviewed via PRs, with full history. |
| P3 | **Automate the obvious** | Machines check completeness, standards and policy; humans judge trade-offs. |
| P4 | **Proportional governance** | Review effort scales with risk (Tier 0 / 1 / 2). |
| P5 | **Transparent and collaborative** | All discussion is visible in the PR and Teams channel. |
| P6 | **Human-in-the-loop AI** | LLM feedback is advisory; ARB members make decisions. |
| P7 | **Decisions are durable** | Every decision is recorded as an ADR / decision record in Git. |

---

## 3. Roles and Responsibilities (RACI)

| Role | Description |
|------|-------------|
| **Product Owner (PO)** | Raises the initiative in JIRA; owns business case. |
| **Program / Portfolio Owner** | Validates business details; confirms whether ARB review is required. |
| **SME / Solution Architect** | Authors the GSL design document; raises the PR; responds to feedback. |
| **Domain Architects** (Security, Data, Infra, Integration, Cloud) | Peer reviewers via CODEOWNERS; ARB voting members for their domain. |
| **ARB Chair** | Runs the ARB meeting; casts final decision. |
| **ARB Secretariat** | Owns the process, agenda, minutes, records and metrics. |
| **GSL Bot (automation)** | GitHub Actions + LLM + Power Automate + JIRA Automation. |

| Activity | PO | Program Owner | SME | Domain Architects | ARB Chair | Secretariat | GSL Bot |
|----------|----|---------------|-----|-------------------|-----------|-------------|---------|
| Raise initiative in JIRA | **R/A** | C | C | – | – | I | – |
| Triage / ARB determination | C | **A** | C | C | I | R | R (scoring) |
| Create ARB ticket & Teams channel | I | I | I | I | I | A | **R** |
| Author GSL document | C | I | **R/A** | C | – | I | – |
| Automated PR review | I | – | I | I | – | A | **R** |
| Peer review | – | – | C | **R** | I | A | – |
| Schedule ARB meeting | I | I | I | I | C | **A** | R |
| ARB decision | I | I | C | R | **A** | R | – |
| Record decision in Git / JIRA | I | I | I | I | I | **A** | R |
| Track conditions | I | I | **R** | C | I | A | R (reminders) |

R = Responsible, A = Accountable, C = Consulted, I = Informed

---

## 4. End-to-End Process Overview

```mermaid
flowchart TD
    A[PO submits Initiative form in JIRA] --> B{Auto risk scoring\n+ Program Owner check}
    B -- Tier 0: Low risk / conforms to pattern --> C[Self-certify checklist\nNo ARB required]
    B -- Tier 1: Medium --> D[Create ARB JIRA ticket\nAsync review]
    B -- Tier 2: High --> E[Create ARB JIRA ticket\nFull ARB meeting]
    D --> F[Auto-create Teams channel/thread\n+ Git branch from GSL template]
    E --> F
    F --> G[SME fills GSL template\nin markdown]
    G --> H[SME opens Pull Request]
    H --> I[GitHub Action:\nlint, schema, completeness,\ndiagram render, policy checks]
    I --> J[LLM review using skills.md\nposts PR comments + readiness score]
    J --> K{Readiness score\n>= threshold?}
    K -- No --> G
    K -- Yes --> L[Peer review by\nDomain Architects - CODEOWNERS]
    L --> M{Tier?}
    M -- Tier 1 --> N[Async approval in PR\n+ Teams adaptive card]
    M -- Tier 2 --> O[AI-assisted scheduling\nof ARB meeting in Teams]
    O --> P[ARB meeting:\nAI notes + MoSCoW]
    P --> Q{Decision}
    N --> Q
    Q -- Approved / Approved w/ conditions --> R[Merge PR\nDecision record + minutes in Git\nUpdate JIRA]
    Q -- Rejected / Deferred --> S[Record decision in Git\nPR closed or returned\nUpdate JIRA]
    R --> T[Track conditions\nautomated reminders]
    C --> U[Record self-certification in Git]
```

### 4.1 Stage summary

| Stage | Trigger | Primary tool | Output | Target duration |
|-------|---------|--------------|--------|-----------------|
| 1. Intake | PO idea | JIRA form | Initiative ticket | Same day |
| 2. Triage | Ticket created | JIRA Automation | Tier + ARB ticket | ≤ 2 business days |
| 3. Authoring | ARB ticket created | Git + template | Draft GSL doc | Team-driven |
| 4. Automated review | PR opened/updated | GitHub Actions + LLM | PR comments, score | ≤ 10 minutes |
| 5. Peer review | Score ≥ threshold | GitHub + Teams | Approvals / changes | ≤ 5 business days |
| 6. ARB meeting | Peer review done (Tier 2) | Teams | Minutes, MoSCoW, decision | Next ARB slot (≤ 10 days) |
| 7. Record | Decision made | Git + JIRA | Decision record, merged PR | ≤ 1 business day |
| 8. Follow-up | Conditions exist | JIRA + Teams | Conditions closed | Per condition due date |

---

## 5. Stage Details

### Stage 1: Initiative Intake (JIRA)

**Who:** Product Owner
**Tool:** JIRA (Service Management portal form or a custom "Initiative" issue type)

#### 1.1 Intake form fields

| Section | Field | Type | Used for |
|---------|-------|------|----------|
| Business | Initiative name | Text | Title |
| | Business problem / objective | Long text | Context for AI review |
| | Business unit / Program | Select | Routing |
| | Estimated budget | Range select | Risk scoring |
| | Target go-live date | Date | SLA planning |
| | Regulatory impact (e.g., SOX, GDPR, PCI, HIPAA) | Multi-select | Risk scoring |
| Technical | New system or change to existing? | Select | Risk scoring |
| | Hosting (On-prem / Cloud / SaaS / Hybrid) | Select | Routing to Infra/Cloud |
| | Data classification (Public / Internal / Confidential / Restricted) | Select | Routing to Security/Data |
| | Customer-facing? | Yes/No | Risk scoring |
| | New vendor or third party? | Yes/No | Routing to Procurement/Security |
| | Uses technology outside approved tech radar? | Yes/No | Risk scoring |
| | Number of integrations impacted | Number | Risk scoring |
| | Uses an approved reference pattern? (link) | URL | Self-certify eligibility |
| People | SME / Solution Architect | User picker | Assignment |
| | Program Owner | User picker | Approval |

#### 1.2 Automation at intake
- JIRA Automation validates mandatory fields and blocks submission if incomplete.
- An **LLM summary** of the business problem is added as a comment to help triage.
- Duplicate detection: the bot searches existing initiatives/ARB tickets for similar
  titles/descriptions and links potential duplicates.

---

### Stage 2: Triage and ARB Determination

**Who:** Program Owner (accountable), GSL Bot (scoring), ARB Secretariat (oversight)

#### 2.1 Automated risk scoring
JIRA Automation (or a small webhook service) calculates a **GSL Risk Score** from the
intake fields. Example weighting (to be calibrated):

| Criterion | Points |
|-----------|--------|
| New system (vs. change) | +3 |
| Customer-facing | +2 |
| Data classification Confidential / Restricted | +3 / +5 |
| Regulatory impact (per regulation) | +2 each |
| New vendor / third party | +3 |
| Technology outside tech radar | +4 |
| > 3 integrations impacted | +2 |
| Budget above threshold | +3 |
| Uses approved reference pattern (verified) | −4 |

#### 2.2 Review tiers

| Tier | Score | Review path | ARB ticket? |
|------|-------|-------------|-------------|
| **Tier 0 – Self-certify** | 0–4 | SME completes a self-certification checklist; automated checks only. Recorded in Git. | No (linked record only) |
| **Tier 1 – Async review** | 5–11 | Full GSL template, automated review, domain architect approvals in PR. No meeting unless escalated. | Yes |
| **Tier 2 – Full ARB** | ≥ 12, or any "Restricted" data, or tech outside radar | Full GSL template, automated review, peer review, ARB meeting. | Yes |

#### 2.3 Program Owner confirmation
1. Bot posts the proposed tier to the Program Owner as a **Teams Adaptive Card**
   with buttons: `Confirm` · `Escalate tier` · `Downgrade tier (justify)`.
2. Downgrades require a justification and are visible in the ARB metrics report.
3. On confirmation, JIRA Automation:
   - Creates the **ARB JIRA ticket** (project `ARB`), linked to the Initiative.
   - Sets the required reviewers (domains) based on intake answers.
   - Calls a webhook / GitHub Action (`repository_dispatch`) to **scaffold the design
     folder and branch** from the GSL template (see Stage 3).
   - Creates a **Teams channel or thread** for the initiative and posts the links
     (JIRA, Git branch, template, guidance).

---

### Stage 3: Design Authoring (GSL Template in Git)

**Who:** SME / Solution Architect

#### 3.1 Scaffolding (automated)
The bot creates:
- Branch: `arb/ARB-123-<short-name>`
- Folder: `initiatives/ARB-123-<short-name>/` containing:
  - `gsl-design.md` – copy of `templates/gsl-template.md`, front-matter pre-filled
    from JIRA (name, PO, SME, tier, data classification, etc.)
  - `diagrams/` – for C4 diagrams (Mermaid / PlantUML / Structurizr DSL preferred
    over images so they can be diffed and reviewed)
  - `adr/` – Architecture Decision Records
- A **draft PR** so automated feedback starts from the first commit.

#### 3.2 GSL template sections (summary)
The full template lives in `templates/gsl-template.md`. Required sections:

1. Contents
2. System overview
3. Key contacts
4. Change history
5. Approval history
6. Logical architecture (C4 Level 1 – Context, Level 2 – Container)
7. Physical architecture (C4 deployment / physical view)
8. Infrastructure requirements, design and sizing
9. Cyber security requirements
10. Non-functional requirements (NFRs)
    - Availability
    - Performance
    - Capacity
11. Architecture Decision Record (ADR) table

Each section carries **guidance comments** and a **"Not applicable – justification"**
option so the automated checker can tell "skipped" from "forgotten".

#### 3.3 Authoring support
- SMEs may use an AI assistant (e.g., Copilot / Claude in IDE) loaded with the same
  `skills.md` rules to draft and self-check *before* pushing.
- Office hours: Domain architects hold a weekly drop-in in the GSL Teams channel.

---

### Stage 4: Pull Request and Automated AI Review

**Trigger:** PR opened, updated (`synchronize`), or marked "Ready for review".
**Tool:** GitHub Actions workflow `.github/workflows/gsl-review.yml`

#### 4.1 Deterministic checks (fast, no LLM)

| Check | Description | Blocking? |
|-------|-------------|-----------|
| Markdown lint | Formatting consistency (`markdownlint`) | No |
| Front-matter schema | Required metadata present and valid (JSON Schema) | Yes |
| Section completeness | All mandatory headings present; no empty sections or leftover `TODO` placeholders | Yes |
| Diagram rendering | Mermaid / PlantUML diagrams compile | Yes |
| Link check | Internal/external links resolve | No |
| JIRA linkage | PR title/branch references a valid ARB ticket | Yes |
| Secrets scan | No credentials, keys, IPs or hostnames that shouldn't be shared | Yes |
| Policy-as-code | e.g., Restricted data ⇒ encryption at rest/in transit stated; Prod ⇒ DR RTO/RPO stated (OPA/Conftest or custom script) | Yes |
| Tech radar check | Listed technologies compared to approved tech radar | Warn |

#### 4.2 LLM review (advisory)
1. The Action extracts the design document (and diagrams source) and loads review rules
   from `skills/` (e.g., `skills/gsl-review/SKILL.md`) – principles, standards,
   reference patterns and per-section checklists.
2. The LLM returns **structured JSON** (validated against a schema), for example:
   ```json
   {
     "readiness_score": 72,
     "summary": "Well-defined context; NFRs and DR strategy incomplete.",
     "findings": [
       {
         "section": "Availability",
         "severity": "major",
         "issue": "No RTO/RPO stated for a customer-facing system.",
         "recommendation": "State RTO/RPO and DR pattern (e.g., warm standby).",
         "reference": "Standard: Availability-01"
       }
     ],
     "moscow_suggestions": { "must": [], "should": [], "could": [], "wont": [] },
     "questions_for_arb": []
   }
   ```
3. The Action then:
   - Posts a **summary comment** on the PR (updated in place, not duplicated) and
     **inline review comments** on the relevant lines.
   - Applies labels: `gsl:needs-work`, `gsl:ready-for-peer-review`, `domain:security`, etc.
   - Updates the ARB JIRA ticket (readiness score, status, link to PR).
   - Posts a short notification to the initiative Teams channel.

#### 4.3 Readiness gate
| Readiness score | Result |
|-----------------|--------|
| < 60 | `gsl:needs-work` – SME iterates; no human reviewers requested yet |
| 60–79 | `gsl:ready-for-peer-review` with open majors listed |
| ≥ 80 and no blocking findings | `gsl:ready-for-peer-review` + `gsl:ready-for-arb` (eligible for ARB agenda) |
| AI review unavailable | `gsl:manual-review-required`; gate passes on deterministic checks only |

> Thresholds are starting points and should be calibrated after the first ~10 reviews.
> They live in `.github/gsl/config.yml`. The score is recalculated in code from the
> findings (not taken from the LLM) so it is deterministic and auditable.

The workflow sets the commit status **`gsl/readiness-gate`**: it fails on any blocking
deterministic check or when the band is `needs-work`.

#### 4.4 SME interaction with the bot
- SME (repo member/collaborator) can comment `/gsl recheck` to re-run the review.
- *Planned:* `/gsl explain <finding-id>` for more detail, and
  `/gsl dispute <finding-id> <reason>` to surface disputes to the domain architect and
  track them to improve the review rules.

---

### Stage 5: Collaborative Peer Review (Teams)

- When a PR first reaches `ready-for-peer-review`, the GSL bot requests domain architect
  teams automatically, based on tier, front matter (e.g., Restricted data ⇒ Security + Data)
  and the domains of open findings (mapping in `.github/gsl/config.yml`). `CODEOWNERS`
  only works on file paths, so it covers the Secretariat and governance files, not
  sections inside the design document.
- Review conversations happen **in the PR** (single source of truth); Teams receives
  notifications and Adaptive Cards for quick actions (`Approve`, `Request changes`,
  `Open PR`).
- For complex topics, a reviewer can type `/gsl huddle` to have the bot create a short
  Teams meeting with the SME and relevant domain architect.
- **Tier 1:** When all required domain approvals are present and checks pass, the
  Secretariat (or Chair) gives final async approval → go to Stage 7.
- **Tier 2:** When peer review completes, the bot adds the initiative to the next ARB
  agenda → Stage 6.

---

### Stage 6: ARB Meeting

#### 6.1 AI-assisted scheduling
1. Power Automate / Microsoft Graph (`findMeetingTimes`) finds a slot within the ARB
   window that works for: ARB Chair, required domain architects, SME, PO and Program
   Owner (optional attendees: other impacted system owners from the doc's
   "Key contacts").
2. The Teams meeting is created **inside the initiative's channel** so recordings,
   transcript and notes stay with the initiative.
3. The invite automatically includes:
   - Link to the PR and rendered design document
   - LLM-generated **pre-read brief** (1 page: summary, key risks, open findings,
     proposed MoSCoW items, questions for ARB)
   - Agenda (timeboxed)

#### 6.2 Standard agenda (45–60 minutes)

| Time | Item | Owner |
|------|------|-------|
| 5 min | Context and objectives | PO |
| 15 min | Architecture walkthrough (C4 L1 → L2 → physical) | SME |
| 15 min | Open findings, risks and NFRs | Domain architects |
| 10 min | MoSCoW conditions and decision | ARB Chair |
| 5 min | Actions and next steps | Secretariat |

#### 6.3 Meeting notes (AI-assisted)
- Teams **transcription and recording** enabled (attendees informed at the start).
- Teams Copilot (or the GSL bot via Graph transcript API + LLM) produces draft minutes
  using a fixed structure:
  - Attendees / quorum check
  - Summary of discussion per topic
  - Decisions
  - **MoSCoW statements** (see below)
  - Action items (owner, due date)
  - Risks raised
- Secretariat reviews and corrects the draft within **1 business day** — AI drafts,
  humans approve.

#### 6.4 MoSCoW statements
ARB outcomes are captured as MoSCoW-prioritised conditions:

| Priority | Meaning in ARB context | Example |
|----------|------------------------|---------|
| **Must** | Mandatory condition before go-live (or before next phase). Tracked as blocking. | "Must implement MFA for all admin access before production." |
| **Should** | Strongly recommended; deviation needs documented justification. | "Should use the enterprise API gateway rather than direct integration." |
| **Could** | Optional improvement; nice to have. | "Could adopt the shared observability dashboard." |
| **Won't (this time)** | Explicitly out of scope now; recorded to avoid re-litigation. | "Won't implement multi-region active-active in Phase 1." |

Each Must/Should becomes a JIRA sub-task on the ARB ticket with an owner and due date.

#### 6.5 Quorum
- Chair (or delegate) + at least one architect from each required domain.
- Without quorum the item is deferred automatically and re-scheduled by the bot.

---

### Stage 7: Decision, Record and Close-out

#### 7.1 Decision outcomes

| Outcome | Meaning | Git action | JIRA action |
|---------|---------|-----------|-------------|
| **Approved** | Proceed as designed | Merge PR | ARB ticket → Approved |
| **Approved with conditions** | Proceed; Must conditions tracked | Merge PR | Approved-Conditional; sub-tasks created |
| **Deferred** | More information needed | PR stays open, label `gsl:deferred` | Status → Deferred; re-review date set |
| **Rejected** | Do not proceed as proposed | PR closed (not deleted), decision recorded | Status → Rejected |

#### 7.2 What gets stored in Git (system of record)
In `initiatives/ARB-123-<short-name>/`:
- `gsl-design.md` – final approved version (with updated *Approval history* table)
- `decision-record.md` – outcome, date, approvers, MoSCoW conditions, rationale
- `minutes/YYYY-MM-DD-arb-minutes.md` – approved minutes
- `adr/ADR-xxx-*.md` – decisions made during the review
- `ai-review/` – final LLM review JSON (for audit and model tuning)

The bot opens a small "record" PR (or commits to the existing PR before merge) with
these files; the Secretariat approves it. A Git tag such as
`arb/ARB-123/approved-2026-12-29` marks the approved baseline.

> Rejected and deferred decisions are also stored so the history is complete.

#### 7.3 Notifications
- Teams channel post + Adaptive Card summary to PO, Program Owner, SME.
- JIRA Initiative updated and linked to the decision record.

---

### Stage 8: Condition Tracking and Follow-up

- Each Must/Should condition = JIRA sub-task with due date.
- **Automated reminders** (Power Automate / JIRA Automation):
  - 7 days and 1 day before due date → Teams message to owner
  - Overdue → Teams message to owner + Program Owner; weekly digest to ARB Chair
- SME closes a condition by updating the design doc via PR; the bot re-runs the
  relevant checks and links evidence to the JIRA sub-task.
- Post-implementation review (optional, Tier 2): 30–90 days after go-live, the bot
  schedules a short check that the as-built matches the approved design.

---

## 6. Automation and Integration Architecture

```mermaid
flowchart LR
    JIRA[JIRA\nIntake + ARB project] -- webhook --> PA[Power Automate /\nGSL integration service]
    PA -- repository_dispatch --> GH[GitHub\nRepo + Actions]
    GH -- PR events --> ACT[GSL Review Action]
    ACT -- prompt + skills.md --> LLM[LLM API\nEnterprise-approved]
    ACT -- comments/labels --> GH
    ACT -- REST API --> JIRA
    ACT -- webhook / Graph --> TEAMS[Microsoft Teams\nChannels, Adaptive Cards,\nMeetings, Transcripts]
    PA -- Graph API --> TEAMS
    TEAMS -- card actions --> PA
```

| Integration | Mechanism | Purpose |
|-------------|-----------|---------|
| JIRA → GitHub | JIRA Automation webhook → `repository_dispatch` | Scaffold branch/folder/draft PR |
| GitHub → JIRA | GitHub for Jira app + REST API from Action | Status, readiness score, links |
| GitHub → LLM | Action calls enterprise LLM endpoint | Automated design review |
| GitHub/JIRA → Teams | Teams Workflows / Incoming webhook / Graph | Notifications, Adaptive Cards |
| Teams → JIRA/GitHub | Power Automate on card actions | Approvals, tier confirmation |
| Teams meetings | Microsoft Graph (calendar, onlineMeetings, transcripts) | Scheduling, notes |

**Secrets:** stored in GitHub Actions secrets / OIDC federation and Power Automate
connections — never in the repository.

---

## 7. SLAs, Reminders and Escalations

| Event | SLA | Reminder | Escalation |
|-------|-----|----------|------------|
| Tier confirmation by Program Owner | 2 business days | Day 1 | Day 3 → ARB Secretariat |
| Automated PR review | 10 minutes | – | Action failure → Secretariat alert |
| Peer review per domain | 5 business days | Day 3 | Day 6 → Domain lead |
| ARB scheduling after peer review | Next ARB slot (≤ 10 business days) | – | Secretariat |
| Minutes published | 1 business day after meeting | Same day | Day 2 → ARB Chair |
| Condition due | As agreed | 7 days, 1 day before | Overdue → Program Owner + Chair digest |
| Stale PR (no activity) | 14 days | Day 10 | Day 21 → auto-label `gsl:stale`, notify PO |

---

## 8. Repository Structure

```
arbprocess/
├── docs/
│   └── gsl-process.md            # this document
├── templates/
│   ├── gsl-template.md           # GSL design template
│   ├── decision-record.md        # ARB decision template
│   ├── minutes-template.md       # ARB minutes template
│   ├── adr-template.md           # ADR template
│   └── self-certify-checklist.md # Tier 0 checklist
├── skills/
│   ├── gsl-process/SKILL.md      # process overview for AI assistants
│   ├── gsl-template/SKILL.md     # template guidance for AI assistants
│   └── gsl-review/SKILL.md       # review rules/standards used by the LLM in CI
├── schemas/
│   ├── gsl-frontmatter.schema.json
│   └── llm-review-output.schema.json
├── policies/                     # policy-as-code rules (OPA/Rego or scripts)
├── initiatives/
│   └── ARB-123-short-name/
│       ├── gsl-design.md
│       ├── decision-record.md
│       ├── diagrams/
│       ├── adr/
│       ├── minutes/
│       └── ai-review/
├── .github/
│   ├── workflows/
│   │   ├── gsl-review.yml        # deterministic checks + LLM review + publish + gate
│   │   ├── gsl-scaffold.yml      # (planned) JIRA → branch/folder/draft PR
│   │   └── gsl-reminders.yml     # (planned) SLA reminders and escalations
│   ├── gsl/
│   │   ├── config.yml            # model, thresholds, labels, reviewer mapping, required sections
│   │   └── puppeteer-config.json # Mermaid CLI settings for CI
│   ├── scripts/gsl/
│   │   ├── check_doc.py          # deterministic checks
│   │   ├── llm_review.py         # LLM review against skills/gsl-review/SKILL.md
│   │   ├── score.py              # readiness score (computed in code)
│   │   ├── post_results.py       # PR comment, labels, reviewers, JIRA, Teams, gate
│   │   └── common.py
│   ├── CODEOWNERS
│   └── pull_request_template.md
└── CLAUDE.md
```

Branch protection on `main`: required status check **`gsl/readiness-gate`**, required
CODEOWNER approvals, no direct pushes. Review scripts and rules always run from the
default branch, so a PR cannot change how it is reviewed.

---

## 9. AI Usage Guardrails

1. **Advisory only** – LLM output never approves or rejects; humans decide.
2. **Approved models only** – use the enterprise-approved LLM endpoint with no training
   on submitted data; data residency per policy.
3. **Data minimisation** – secrets scan runs *before* the LLM step; Restricted content
   may be redacted or reviewed by a private/self-hosted model.
4. **Structured, validated output** – JSON schema enforced; malformed output fails
   gracefully with a "manual review required" comment.
5. **Prompt and rules under version control** – `skills/` changes go through PR review
   by the ARB Secretariat, so review criteria are transparent and auditable.
6. **Traceability** – each AI comment includes model, rules version (commit SHA) and
   timestamp.
7. **Feedback loop** – disputed findings and reviewer overrides are logged to tune rules
   and reduce false positives.
8. **Transparency in meetings** – participants are informed that transcription/AI
   notes are in use.

---

## 10. Metrics and Continuous Improvement

A monthly dashboard (generated by a scheduled Action from JIRA + GitHub data):

| Metric | Why it matters |
|--------|----------------|
| Intake → decision lead time (by tier) | Overall process efficiency |
| Time in each stage | Find bottlenecks |
| Avg. readiness score at first PR vs. at ARB | Effectiveness of shift-left feedback |
| % initiatives handled at Tier 0 / 1 / 2 | Proportional governance working? |
| Number of PR iterations before peer review | Template/guidance quality |
| AI finding acceptance vs. dispute rate | LLM rule quality |
| Conditions overdue | Follow-through |
| Rework found post-approval | Quality of review |
| SME satisfaction (quick Teams poll after decision) | Experience |

Quarterly retrospective by the ARB Secretariat updates this document, the template and
the `skills/` rules.

---

## 11. Further Automation Opportunities

| # | Idea | Benefit |
|---|------|---------|
| 1 | **Reference pattern catalogue** in Git; LLM matches designs to patterns and pre-fills sections | Faster authoring; more Tier 0 |
| 2 | **Tech radar as data** (YAML) checked automatically | Objective tech compliance |
| 3 | **Diagram-from-text**: generate C4 Mermaid drafts from the system overview | Lower authoring effort |
| 4 | **Similar-decision search** (embeddings over past decision records/ADRs) | Consistency; reuse precedents |
| 5 | **Auto-generated pre-read brief and slide deck** from the design doc | Less meeting prep |
| 6 | **Teams bot (`@GSL`)** answering "What's the status of ARB-123?" or "What does the template need for capacity?" | Self-service |
| 7 | **CMDB / service catalogue sync** on approval | Keeps inventory current |
| 8 | **Cost estimate check** (e.g., cloud pricing calculator export vs. stated budget) | FinOps early |
| 9 | **Threat-model starter** (STRIDE) generated from the C4 diagrams for Security review | Security shifted left |
| 10 | **IaC conformance** later in delivery: compare Terraform/Bicep with approved physical architecture | Design-to-build drift detection |
| 11 | **Publish rendered docs** (MkDocs / GitHub Pages / Confluence sync) for non-Git users | Broader accessibility |
| 12 | **Auto-expiring approvals** (e.g., 12 months without build start → re-validation) | Decisions stay current |

---

## 12. Open Decisions

| # | Question | Options | Owner |
|---|----------|---------|-------|
| 1 | JIRA intake form technology | JSM portal form vs. custom issue type + Forms | Secretariat |
| 2 | Teams integration approach | Power Automate vs. custom bot (Bot Framework / Graph) | EA + Collaboration team |
| 3 | LLM provider and hosting | Enterprise-approved LLM; data residency review | Security + EA |
| 4 | Risk-score weights and tier thresholds | Calibrate after pilot | ARB Chair |
| 5 | Readiness score threshold | Start at 60/80; tune after 10 reviews | Secretariat |
| 6 | Long-term record store | Git only vs. Git + Confluence/SharePoint mirror | Secretariat |
| 7 | Pilot scope | 1–2 programs for 1 quarter | ARB Chair |

---

## 13. Glossary

| Term | Definition |
|------|-----------|
| **ARB** | Architecture Review Board |
| **GSL** | Governance Shift-Left – moving governance checks earlier and automating them |
| **SME** | Subject Matter Expert / Solution Architect authoring the design |
| **ADR** | Architecture Decision Record |
| **C4** | Context, Container, Component, Code – architecture diagram model |
| **MoSCoW** | Must, Should, Could, Won't prioritisation |
| **NFR** | Non-Functional Requirement |
| **RTO / RPO** | Recovery Time / Recovery Point Objective |
| **Readiness score** | Automated 0–100 score of design completeness and quality |
| **Adaptive Card** | Interactive card in Microsoft Teams used for quick actions |
