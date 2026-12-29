---
# TIER 0 SELF-CERTIFICATION – stored at initiatives/<ARB-ID>-<short-name>/self-certify.md
arb_id: ARB-000                    # linked record ID (no full ARB review)
initiative_id: INIT-000
title: "<Initiative name>"
tier: 0
reference_pattern: "<link to approved reference pattern>"
certified_by: "<SME name>"
certified_date: YYYY-MM-DD
program_owner_ack: "<Program Owner name>"
data_classification: internal      # public | internal (confidential / restricted are not eligible)
---

# Tier 0 Self-Certification – <Initiative name>

> **Use this only if** the initiative was triaged as **Tier 0** and follows an approved
> reference pattern **without deviation**. If any answer below is "No", stop and ask the
> ARB Secretariat to re-triage to Tier 1.
>
> The GSL bot checks this file automatically. Any "No", or a missing justification, fails
> the check and the initiative is moved to Tier 1.

## 1. Summary

| Item | Value |
|------|-------|
| What is being delivered | <1–3 sentences> |
| Reference pattern used | <name and link> |
| Pattern version | <version> |
| Target go-live | YYYY-MM-DD |
| Run / support team | <team> |

## 2. Eligibility

| # | Check | Yes / No | Evidence / notes |
|---|-------|----------|------------------|
| E1 | Data classification is Public or Internal (no Confidential / Restricted data) | <Yes> | |
| E2 | No personal data, or only personal data the pattern already approves | <Yes> | |
| E3 | Not customer-facing, or the pattern explicitly covers customer-facing use | <Yes> | |
| E4 | No new vendor, SaaS or third party | <Yes> | |
| E5 | All technologies are on the approved tech radar | <Yes> | |
| E6 | No new regulatory impact (GDPR, PCI, SOX, HIPAA, etc.) | <Yes> | |
| E7 | No deviation from the reference pattern | <Yes> | |

## 3. Pattern conformance

| # | Check | Yes / No | Evidence / notes |
|---|-------|----------|------------------|
| P1 | Deployed with the pattern's approved IaC modules (unchanged, or only parameters changed) | <Yes> | <repo / module link> |
| P2 | Hosting region and network zones match the pattern | <Yes> | |
| P3 | Authentication uses enterprise SSO / managed identities as the pattern requires | <Yes> | |
| P4 | Encryption in transit and at rest enabled as the pattern requires | <Yes> | |
| P5 | Secrets stored in the approved vault; none in code or config | <Yes> | |
| P6 | Logging and monitoring connected to enterprise platforms (incl. SIEM where required) | <Yes> | |
| P7 | Backup configured to the pattern's defaults | <Yes> | |
| P8 | Availability target is within what the pattern supports | <Yes> | <target> |
| P9 | Dependency and image scanning enabled in CI/CD | <Yes> | <pipeline link> |
| P10 | Support model agreed with the run team | <Yes> | |

## 4. Basic NFRs

| Requirement | Target |
|-------------|--------|
| Availability | <e.g., 99.5% business hours> |
| RTO / RPO | <e.g., 24h / 24h> |
| Expected users / volume | <numbers> |
| Estimated monthly cost | <amount> |

## 5. Declaration

I confirm that this initiative follows the referenced approved pattern without deviation,
that the answers above are accurate, and that I will raise it for re-triage if the design
changes in a way that affects any of these checks.

| Role | Name | Date |
|------|------|------|
| SME / Solution Architect | <name> | YYYY-MM-DD |
| Program Owner (acknowledgement) | <name> | YYYY-MM-DD |
