---
# ARCHITECTURE DECISION RECORD – stored at initiatives/<ARB-ID>-<short-name>/adr/ADR-NNN-<short-title>.md
adr_id: ADR-001
title: "<Short decision title>"
arb_id: ARB-000
status: proposed                  # proposed | accepted | rejected | superseded | deprecated
date: YYYY-MM-DD
deciders: ["<name>", "<name>"]
deviation_from_standard: false    # true if this deviates from enterprise standards or the tech radar
standard_reference: ""            # standard / tech radar entry affected (if deviation)
supersedes: null                  # e.g., ADR-000
superseded_by: null
---

# ADR-001: <Short decision title>

## Status
<Proposed / Accepted / Rejected / Superseded by ADR-xxx / Deprecated>

## Context
<!-- What is the issue or force that requires a decision? Include business drivers, technical
     constraints, NFRs, and any enterprise standards that apply. Keep it factual. -->
<Context.>

## Decision drivers
<!-- The criteria used to compare options, e.g., cost, security, operability, time to market,
     skills available, alignment with tech radar. -->
- <driver>
- <driver>

## Options considered
<!-- [ADR-03] At least two options. "Do nothing" counts if realistic. -->

| Criterion | Option 1: <name> | Option 2: <name> | Option 3: <name> |
|-----------|------------------|------------------|------------------|
| <driver> | <assessment> | <assessment> | <assessment> |
| <driver> | <assessment> | <assessment> | <assessment> |
| Cost (indicative) | <amount> | <amount> | <amount> |
| On tech radar? | <Yes / No> | <Yes / No> | <Yes / No> |

### Option 1: <name>
- **Pros:** <pros>
- **Cons:** <cons>

### Option 2: <name>
- **Pros:** <pros>
- **Cons:** <cons>

## Decision
<!-- State the chosen option clearly: "We will ..." -->
We will <decision>.

## Rationale
<Why this option best meets the decision drivers.>

## Consequences
<!-- What becomes easier or harder? New risks? Follow-up work? -->
- **Positive:** <consequence>
- **Negative / trade-offs:** <consequence>
- **Follow-up actions:** <action>

## Deviation from standard (if applicable)
<!-- [ADR-04] Mandatory if deviation_from_standard is true. -->

| Item | Detail |
|------|--------|
| Standard / tech radar item | <reference> |
| Why the standard can't be followed | <reason> |
| Risk of deviation | <risk> |
| Exit / remediation plan | <plan, date> |

## References
- <links to design doc sections, vendor docs, standards>
