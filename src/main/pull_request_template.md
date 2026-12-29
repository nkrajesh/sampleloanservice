<!--
PR title format:  ARB-123: <Initiative name>
Branch format:    arb/ARB-123-<short-name>
One initiative per PR. The GSL bot reviews every push; comment "/gsl recheck" to re-run.
-->

## Initiative

| Item | Value |
|------|-------|
| ARB ticket | ARB-<number> |
| JIRA initiative | <link> |
| Tier | <0 – self-certify / 1 – async review / 2 – full ARB> |
| SME / Solution Architect | <name> |
| Product Owner | <name> |

## What this PR contains
- [ ] New GSL design document
- [ ] Update to an existing design (addresses review findings / ARB conditions)
- [ ] Tier 0 self-certification
- [ ] Decision record / minutes (ARB Secretariat only)

## Summary of changes
<!-- For updates: which findings or ARB conditions does this address? e.g. "Fixes F-003 (AVL-02), C1" -->

## Author checklist
- [ ] Front matter is complete (ARB ID, tier, data classification, hosting, etc.)
- [ ] All mandatory sections are filled in, or say "Not applicable – <reason>"
- [ ] No `<placeholders>`, `TBD` or `TODO` remain
- [ ] C4 context, container and deployment diagrams are included as Mermaid / PlantUML source
- [ ] NFRs are measurable (number + unit + condition), including RTO / RPO
- [ ] Every significant decision and every deviation from standards has an ADR
- [ ] No secrets, credentials, internal IPs or personal data in the document
- [ ] I self-checked against `skills/gsl-review/SKILL.md`

## Notes for reviewers
<!-- Anything you want domain architects or the ARB to focus on. -->
