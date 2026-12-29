---
# ARB DECISION RECORD – stored at initiatives/<ARB-ID>-<short-name>/decision-record.md
arb_id: ARB-000
initiative_id: INIT-000
title: "<Initiative name>"
tier: 2                                  # 0 | 1 | 2
review_type: arb-meeting                 # self-certify | async | arb-meeting
decision: approved-with-conditions       # approved | approved-with-conditions | deferred | rejected
decision_date: YYYY-MM-DD
design_doc_version: "0.1"                # version of gsl-design.md that was reviewed
design_commit_sha: "<commit SHA>"        # commit reviewed by the ARB
pr: "<link to PR>"
minutes: "minutes/YYYY-MM-DD-arb-minutes.md"
final_readiness_score: 0                 # last automated readiness score before decision
rules_version: "0.1.0"                   # version of skills/gsl-review/SKILL.md used
re_review_date: null                     # YYYY-MM-DD if deferred
approval_expires: YYYY-MM-DD             # e.g., 12 months after decision if build not started
---

# ARB Decision Record – <ARB-ID> <Initiative name>

## 1. Decision

| Item | Value |
|------|-------|
| Decision | **<Approved / Approved with conditions / Deferred / Rejected>** |
| Date | YYYY-MM-DD |
| Review type | <Self-certify / Async review / ARB meeting> |
| ARB Chair (or delegate) | <name> |
| Quorum met | <Yes / No> |
| Design version reviewed | <version> (`<commit SHA>`) |
| Approval valid until | YYYY-MM-DD |

## 2. Rationale
<!-- 3–6 sentences: why the ARB reached this decision. Reference key trade-offs, risks accepted,
     and alignment (or not) with enterprise standards. -->
<Rationale.>

## 3. Conditions (MoSCoW)
<!-- Each Must and Should condition becomes a JIRA sub-task on the ARB ticket.
     Write each as a single, testable statement. -->

| # | Priority | Condition | Owner | Due date | JIRA sub-task | Status |
|---|----------|-----------|-------|----------|---------------|--------|
| C1 | **Must** | <e.g., Must define and test RTO ≤ 4h / RPO ≤ 15m before go-live.> | <name> | YYYY-MM-DD | ARB-000-1 | Open |
| C2 | **Should** | <e.g., Should route external APIs through the enterprise API gateway.> | <name> | YYYY-MM-DD | ARB-000-2 | Open |
| C3 | **Could** | <e.g., Could adopt shared observability dashboards.> | <name> | – | – | – |
| C4 | **Won't (this time)** | <e.g., Won't deliver multi-region active-active in Phase 1.> | – | – | – | Recorded |

## 4. Risks accepted

| # | Risk | Accepted by | Review date |
|---|------|-------------|-------------|
| R1 | <risk> | <name / role> | YYYY-MM-DD |

## 5. Approvers

| Name | Role / domain | Vote (approve / approve with conditions / reject / abstain) | Comments |
|------|---------------|-------------------------------------------------------------|----------|
| <name> | ARB Chair | <vote> | <comments> |
| <name> | Security Architecture | <vote> | <comments> |
| <name> | Infrastructure / Cloud | <vote> | <comments> |
| <name> | Data Architecture | <vote> | <comments> |
| <name> | Integration Architecture | <vote> | <comments> |

## 6. Related records

| Item | Link |
|------|------|
| JIRA initiative | <link> |
| ARB ticket | <link> |
| Pull request | <link> |
| Minutes | [minutes/YYYY-MM-DD-arb-minutes.md](minutes/YYYY-MM-DD-arb-minutes.md) |
| ADRs accepted in this review | <ADR-001, ADR-002> |
| Final AI review output | [ai-review/](ai-review/) |

## 7. Next steps
<!-- e.g., condition follow-up cadence, post-implementation review date (Tier 2), re-review date if deferred. -->
- <Next step>
