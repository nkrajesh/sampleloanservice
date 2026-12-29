---
# ─────────────────────────────────────────────────────────────────────────────
# GSL DESIGN DOCUMENT – FRONT MATTER
# Pre-filled from JIRA by the GSL bot where possible. Check and complete.
# Validated by schemas/gsl-frontmatter.schema.json in the GitHub Action.
# ─────────────────────────────────────────────────────────────────────────────
arb_id: ARB-000                      # ARB JIRA ticket ID (must match PR/branch)
initiative_id: INIT-000              # JIRA initiative ticket ID
title: "<Initiative name>"
template_version: 0.1.0
doc_version: 0.1
status: draft                        # draft | in-review | approved | approved-with-conditions | deferred | rejected
tier: 2                              # 0 = self-certify | 1 = async review | 2 = full ARB
business_unit: "<Business unit / program>"
target_go_live: YYYY-MM-DD
change_type: new                     # new | change | replacement | decommission
replaces_system: ""                  # name of system being replaced (if replacement)
hosting: cloud                       # on-prem | cloud | saas | hybrid
cloud_provider: ""                   # e.g., Azure | AWS | GCP (if cloud)
data_classification: internal        # public | internal | confidential | restricted
contains_personal_data: false
customer_facing: false
internet_facing: false
regulations: []                      # e.g., [GDPR, PCI-DSS, SOX, HIPAA]
new_vendor: false
tech_outside_radar: false
availability_target: "99.9%"
reference_pattern: ""                # link to approved reference pattern, if used
---

# <Initiative name> – GSL Design Document

<!--
HOW TO USE THIS TEMPLATE (this note is hidden when rendered – you can leave it in)
- Fill in every section. If a section doesn't apply, write
  "Not applicable – (reason)". "N/A" on its own fails the automated review.
- Replace every angle-bracket placeholder. Leftover placeholders and to-be-decided
  markers are flagged by the automated checks.
- Guidance is in hidden HTML comments like this one, so you can leave them in.
- Rule IDs in brackets (e.g., [AVL-02]) refer to skills/gsl-review/SKILL.md,
  which the automated reviewer uses. Self-check against it before you open the PR.
- Put diagrams in diagrams/ as Mermaid, PlantUML or Structurizr source, not images only.
-->

---

## Contents

1. [System Overview](#1-system-overview)
2. [Key Contacts](#2-key-contacts)
3. [Change History](#3-change-history)
4. [Approval History](#4-approval-history)
5. [Logical Architecture (C4 Level 1 and Level 2)](#5-logical-architecture-c4-level-1-and-level-2)
6. [Physical Architecture (C4 Deployment View)](#6-physical-architecture-c4-deployment-view)
7. [Infrastructure Requirements, Design and Sizing](#7-infrastructure-requirements-design-and-sizing)
8. [Cyber Security Requirements](#8-cyber-security-requirements)
9. [Non-Functional Requirements](#9-non-functional-requirements)
10. [Assumptions, Constraints, Dependencies and Risks](#10-assumptions-constraints-dependencies-and-risks)
11. [Architecture Decision Records](#11-architecture-decision-records)
12. [Glossary](#12-glossary)

---

## 1. System Overview

### 1.1 Business problem and objective
<!-- [OVR-01] 2–5 sentences: what problem are we solving, for whom, and what does success look like? -->
<Describe the business problem and objective.>

### 1.2 Scope
<!-- [OVR-02] Be explicit. Out-of-scope items often become "Won't" items in the ARB decision. -->

| In scope | Out of scope |
|----------|--------------|
| <item> | <item> |

### 1.3 Users and consumers
<!-- [OVR-03] Include people and systems, with approximate volumes. -->

| User / consumer | Type (internal / external / system) | Approx. number | How they use the system |
|-----------------|-------------------------------------|----------------|-------------------------|
| <e.g., Customer> | External | <e.g., 50,000> | <e.g., Web portal> |

### 1.4 Solution summary
<!-- [OVR-04] New, change or replacement? If replacing, name the system and summarise
     the migration and decommissioning approach. -->
<Short description of the proposed solution.>

### 1.5 Links and timeline
<!-- [OVR-05] [OVR-06] -->

| Item | Value |
|------|-------|
| JIRA initiative | <link> |
| ARB ticket | <link> |
| Business case | <link> |
| Target go-live | <date> |
| Phases / MVP | <e.g., Phase 1 – MVP Q2; Phase 2 – full rollout Q4> |

---

## 2. Key Contacts
<!-- [CON-01] PO, SME and Program Owner are mandatory.
     [CON-02] Add security, infrastructure/operations and support owners.
     [CON-03] List owners of every upstream/downstream system shown in the Context diagram. -->

| Role | Name | Team | Email / Teams |
|------|------|------|---------------|
| Product Owner | <name> | <team> | <contact> |
| SME / Solution Architect | <name> | <team> | <contact> |
| Program Owner | <name> | <team> | <contact> |
| Security Architect | <name> | <team> | <contact> |
| Infrastructure / Operations Owner | <name> | <team> | <contact> |
| Support (Run) Team | <name> | <team> | <contact> |

**Impacted system owners**

| System | Relationship (upstream / downstream) | Owner | Contact |
|--------|--------------------------------------|-------|---------|
| <system> | <upstream> | <name> | <contact> |

---

## 3. Change History
<!-- [HIS-01] Add a row for every meaningful change. -->

| Version | Date | Author | Summary of change |
|---------|------|--------|-------------------|
| 0.1 | YYYY-MM-DD | <name> | Initial draft |

---

## 4. Approval History
<!-- [HIS-02] Leave empty until approvals happen. Do NOT pre-fill "Approved".
     The ARB Secretariat / GSL bot updates this after each decision. -->

| Version | Date | Approver | Role | Decision | Conditions / reference |
|---------|------|----------|------|----------|------------------------|
| | | | | | |

---

## 5. Logical Architecture (C4 Level 1 and Level 2)

### 5.1 System context – C4 Level 1
<!-- [LOG-01] Show the system, its users and every external system it interacts with.
     [LOG-03] Label every interaction with direction and protocol. -->

```mermaid
C4Context
    title System Context – <Initiative name>
    Person(user, "<User>", "<Description>")
    System(sys, "<This system>", "<Description>")
    System_Ext(ext1, "<External system>", "<Description>")
    Rel(user, sys, "Uses", "HTTPS")
    Rel(sys, ext1, "Sends <data>", "HTTPS/REST")
```

<Short narrative of the context diagram.>

### 5.2 Containers – C4 Level 2
<!-- [LOG-02] Applications, services, data stores and how they interact.
     [LOG-08] Use technologies on the approved tech radar, or add an ADR. -->

```mermaid
C4Container
    title Container Diagram – <Initiative name>
    Person(user, "<User>")
    System_Boundary(b, "<This system>") {
        Container(web, "<Web app>", "<Technology>", "<Responsibility>")
        Container(api, "<API>", "<Technology>", "<Responsibility>")
        ContainerDb(db, "<Database>", "<Technology>", "<Data held>")
    }
    System_Ext(ext1, "<External system>")
    Rel(user, web, "Uses", "HTTPS")
    Rel(web, api, "Calls", "HTTPS/REST")
    Rel(api, db, "Reads/writes", "TLS/SQL")
    Rel(api, ext1, "Publishes events", "Kafka")
```

### 5.3 Container catalogue
<!-- [LOG-04] [LOG-05] One row per container shown in 5.2. -->

| Container | Responsibility | Technology | On tech radar? | Data held | Data classification |
|-----------|----------------|------------|----------------|-----------|---------------------|
| <Web app> | <responsibility> | <tech> | Yes / No (ADR-xxx) | <none> | <n/a> |
| <Database> | <responsibility> | <tech> | Yes / No | <data> | <classification> |

### 5.4 Integrations
<!-- [LOG-06] State sync/async and batch/real-time, and why.
     [LOG-07] Say whether enterprise services are reused (API gateway, IAM, messaging, logging).
     If not, give the reason. -->

| # | Source | Target | Data / purpose | Pattern (sync / async, batch / real-time) | Protocol | Frequency / volume | Enterprise service reused |
|---|--------|--------|----------------|-------------------------------------------|----------|--------------------|---------------------------|
| I1 | <source> | <target> | <data> | <async, real-time> | <Kafka> | <e.g., 100 msg/s peak> | <e.g., Enterprise event bus> |

---

## 6. Physical Architecture (C4 Deployment View)

### 6.1 Deployment diagram
<!-- [PHY-01] Show environments (at least Production), hosting location (region / data centre),
     and where each container runs.
     [PHY-02] Show network zones (internet, DMZ, internal, restricted) and traffic crossing them.
     [PHY-04] Show HA/DR topology (zones, regions, standby).
     [XS-01] Every container in 5.2 must appear here. -->

```mermaid
C4Deployment
    title Deployment – Production
    Deployment_Node(region, "<Cloud region / Data centre>") {
        Deployment_Node(dmz, "DMZ / Edge") {
            Container(waf, "WAF / API Gateway", "<Technology>")
        }
        Deployment_Node(app, "Application zone") {
            Container(api, "<API>", "<Runtime, e.g., Kubernetes>")
        }
        Deployment_Node(data, "Data zone") {
            ContainerDb(db, "<Database>", "<Managed DB service>")
        }
    }
    Rel(waf, api, "Routes", "HTTPS")
    Rel(api, db, "Reads/writes", "TLS")
```

### 6.2 Environments
<!-- [PHY-03] -->

| Environment | Purpose | Hosting / region | Differences from Production | Data used (synthetic / masked / production) |
|-------------|---------|------------------|-----------------------------|---------------------------------------------|
| Dev | <purpose> | <region> | <e.g., single instance> | Synthetic |
| Test / UAT | <purpose> | <region> | <differences> | Masked |
| Pre-prod | <purpose> | <region> | <differences> | Masked |
| Production | Live service | <region> | – | Production |

### 6.3 Third-party and SaaS hosting
<!-- [PHY-05] Required if any vendor or SaaS is used. Write "Not applicable – <reason>" otherwise. -->

| Vendor / service | What it does | Data stored / processed | Hosting country / region | Contract / assessment reference |
|------------------|--------------|-------------------------|--------------------------|---------------------------------|
| <vendor> | <function> | <data> | <region> | <reference> |

---

## 7. Infrastructure Requirements, Design and Sizing

### 7.1 Hosting model
<!-- [INF-01] On-prem, IaaS, PaaS, containers, serverless or SaaS, and why. -->
<Hosting model and justification.>

### 7.2 Compute sizing
<!-- [INF-02] Per environment. For PaaS, give the service tier/SKU. [XS-02] Must support the NFRs in section 9. -->

| Component | Environment | Type / SKU | vCPU | Memory (GB) | Instances / nodes (min–max) | Notes |
|-----------|-------------|------------|------|-------------|-----------------------------|-------|
| <API> | Production | <SKU> | <n> | <n> | <2–6> | <auto-scale on CPU > 70%> |

### 7.3 Storage sizing
<!-- [INF-03] -->

| Store | Type (block / file / object / database) | Initial size | Growth per year | Retention | Replication |
|-------|-----------------------------------------|--------------|-----------------|-----------|-------------|
| <Database> | <database> | <e.g., 200 GB> | <e.g., 50 GB> | <e.g., 7 years> | <e.g., zone-redundant> |

### 7.4 Network
<!-- [INF-04] Connectivity, bandwidth, DNS, load balancing, private endpoints, firewall summary. -->

| Item | Requirement |
|------|-------------|
| Connectivity to on-prem / other networks | <e.g., ExpressRoute / VPN / none> |
| Bandwidth | <e.g., 100 Mbps peak> |
| Load balancing | <e.g., L7 load balancer with health probes> |
| DNS | <internal / public zones> |
| Private endpoints | <services using private endpoints> |
| Firewall rules (summary) | <source → destination : port / protocol> |

### 7.5 Scaling
<!-- [INF-05] Manual or auto-scaling, triggers, min/max, expected peak. -->
<Scaling approach.>

### 7.6 Backup and restore
<!-- [INF-06] -->

| Data / component | Backup method | Frequency | Retention | Restore tested? (how often) |
|------------------|---------------|-----------|-----------|-----------------------------|
| <Database> | <e.g., automated snapshots + PITR> | <daily + continuous> | <35 days> | <quarterly> |

### 7.7 Infrastructure as Code and CI/CD
<!-- [INF-07] -->
<IaC tool (e.g., Terraform / Bicep), repository, pipeline stages, deployment strategy (blue-green, canary).>

### 7.8 Monitoring, logging and alerting
<!-- [INF-08] -->

| Item | Approach |
|------|----------|
| Monitoring tool | <tool> |
| Key metrics / SLIs | <e.g., availability, p95 latency, error rate, queue depth> |
| Alert routing | <e.g., on-call rota via incident tool> |
| Log platform and retention | <tool, retention period> |
| Dashboards | <link or description> |

### 7.9 Cost estimate
<!-- [INF-09] Include licences. Attach the pricing calculator export if available. -->

| Item | Environment | Monthly cost | Annual cost | Notes |
|------|-------------|--------------|-------------|-------|
| <Compute> | Production | <amount> | <amount> | <notes> |
| **Total** | | <amount> | <amount> | |

### 7.10 Operational support model
<!-- [INF-10] -->

| Item | Detail |
|------|--------|
| Run team | <team> |
| Support hours | <e.g., 24x7 / business hours> |
| On-call | <yes/no, rota> |
| Runbooks | <link / to be produced by date> |
| Incident / problem process | <ITSM tool and process> |

---

## 8. Cyber Security Requirements
<!-- Strictness depends on data classification and exposure (see the conditional rules, section 6.12
     of the review rules). For Restricted data every item below is mandatory and a threat model is required. -->

### 8.1 Data classification and privacy
<!-- [SEC-01] Must match front matter. [SEC-11] Required if personal data or regulations apply. -->

| Item | Detail |
|------|--------|
| Highest data classification | <public / internal / confidential / restricted> |
| Personal data processed | <yes/no – which categories> |
| Lawful basis / regulation | <e.g., GDPR – contract> |
| Data residency | <countries / regions> |
| Retention and deletion | <policy> |

### 8.2 Identity and access
<!-- [SEC-02] [SEC-03] -->

| Item | Approach |
|------|----------|
| User authentication | <e.g., enterprise SSO (OIDC) + MFA> |
| Service-to-service authentication | <e.g., managed identities / mTLS / OAuth client credentials> |
| Authorisation model | <e.g., RBAC with roles X, Y, Z; least privilege> |
| Privileged access | <e.g., PAM / just-in-time access> |

### 8.3 Data protection
<!-- [SEC-04] [SEC-05] -->

| Item | Approach |
|------|----------|
| Encryption in transit | <e.g., TLS 1.2+ everywhere> |
| Encryption at rest | <e.g., AES-256, platform-managed / customer-managed keys> |
| Key management | <e.g., Key Vault / KMS, rotation policy> |
| Secrets management | <e.g., Key Vault; no secrets in code or config> |

### 8.4 Security operations
<!-- [SEC-06] [SEC-07] -->

| Item | Approach |
|------|----------|
| Security event logging / SIEM | <events logged, SIEM integration> |
| Dependency scanning | <tool> |
| Container / image scanning | <tool> |
| Patching | <approach and frequency> |
| Penetration testing | <planned before go-live? scope> |

### 8.5 Internet exposure
<!-- [SEC-09] Mandatory if anything is internet-facing; otherwise "Not applicable – <reason>". -->

| Control | Approach |
|---------|----------|
| WAF | <product / rules> |
| DDoS protection | <service> |
| API gateway / rate limiting | <product / limits> |

### 8.6 Threat model
<!-- [SEC-08] Summary of key threats (e.g., STRIDE) and mitigations. Link the full threat model if one exists. -->

| # | Threat (STRIDE category) | Affected component | Mitigation | Residual risk |
|---|--------------------------|--------------------|------------|---------------|
| T1 | <e.g., Spoofing – stolen user token> | <API> | <short-lived tokens, MFA> | <Low> |

### 8.7 Third-party security
<!-- [SEC-10] Required for new vendors / SaaS. -->
<Vendor security assessment status and reference, or "Not applicable – <reason>".>

---

## 9. Non-Functional Requirements
<!-- [NFR-01] Every NFR must be measurable: number + unit + condition.
     [NFR-02] Say how each will be tested or monitored. -->

### 9.1 Availability
<!-- [AVL-01..06] [XS-03] The physical HA/DR design in section 6 must support these targets. -->

| Requirement | Target | How verified / monitored |
|-------------|--------|--------------------------|
| Availability | <e.g., 99.9%, 24x7> | <e.g., synthetic monitoring, monthly SLA report> |
| RTO (recovery time objective) | <e.g., 4 hours> | <DR test> |
| RPO (recovery point objective) | <e.g., 15 minutes> | <DR test> |
| DR strategy | <backup-restore / pilot light / warm standby / active-active> | <annual DR test> |
| Maintenance window | <e.g., Sun 02:00–04:00> | – |

**Single points of failure and mitigations**

| Component | Single point of failure? | Mitigation |
|-----------|--------------------------|------------|
| <component> | <yes/no> | <mitigation> |

**Critical dependencies**
<!-- [AVL-05] The system can't be more available than its critical dependencies without mitigation. -->

| Dependency | Its availability | Impact if down | Degraded-mode behaviour |
|------------|------------------|----------------|-------------------------|
| <dependency> | <99.9%> | <impact> | <e.g., queue requests, read-only mode> |

### 9.2 Performance
<!-- [PRF-01..04] -->

| Transaction / operation | Target latency (p95 / p99) | Throughput | Conditions | How tested |
|-------------------------|----------------------------|------------|------------|------------|
| <e.g., Search> | <300 ms / 800 ms> | <200 req/s> | <at peak load> | <load test with tool X> |
| <e.g., Nightly batch> | <completes within 2 h> | <1M records> | <02:00–04:00 window> | <test run> |

**Performance design choices:** <caching, async processing, CDN, indexing, etc.>

### 9.3 Capacity
<!-- [CAP-01..04] [XS-02] Infrastructure sizing in section 7 must support these numbers. -->

| Metric | Initial (go-live) | +1 year | +3 years | Peak vs. average | Notes |
|--------|-------------------|---------|----------|------------------|-------|
| Total users | <n> | <n> | <n> | – | |
| Concurrent users | <n> | <n> | <n> | <e.g., 3x at month end> | |
| Transactions per day | <n> | <n> | <n> | <peak hour %> | |
| Data volume | <GB> | <GB> | <GB> | – | |

**Headroom policy:** <e.g., size for peak + 30%.>

### 9.4 Other NFRs (optional)
<!-- e.g., accessibility, usability, maintainability, portability, observability. -->

| Category | Requirement | Target | How verified |
|----------|-------------|--------|--------------|
| <category> | <requirement> | <target> | <method> |

---

## 10. Assumptions, Constraints, Dependencies and Risks
<!-- [GEN-06] [GEN-07] -->

### 10.1 Assumptions

| # | Assumption | Impact if wrong |
|---|------------|-----------------|
| A1 | <assumption> | <impact> |

### 10.2 Constraints

| # | Constraint | Source (regulatory, budget, technical, timeline) |
|---|------------|--------------------------------------------------|
| C1 | <constraint> | <source> |

### 10.3 Dependencies

| # | Dependency | Owner | Needed by | Status |
|---|------------|-------|-----------|--------|
| D1 | <dependency> | <owner> | <date> | <status> |

### 10.4 Risks

| # | Risk | Likelihood (L/M/H) | Impact (L/M/H) | Mitigation | Owner |
|---|------|--------------------|----------------|------------|-------|
| R1 | <risk> | <M> | <H> | <mitigation> | <owner> |

---

## 11. Architecture Decision Records
<!-- [ADR-01] Keep this table up to date. Full ADRs go in adr/ (use templates/adr-template.md).
     [ADR-02] One ADR per significant decision: technology choice, hosting, integration pattern.
     [ADR-03] Each ADR states context, at least 2 options considered, the decision and its consequences.
     [ADR-04] Any deviation from enterprise standards or the tech radar MUST have an ADR. -->

| ADR ID | Title | Status (proposed / accepted / superseded / rejected) | Date | Deviation from standard? | Link |
|--------|-------|-------------------------------------------------------|------|--------------------------|------|
| ADR-001 | <e.g., Use managed PostgreSQL for transactional data> | Proposed | YYYY-MM-DD | No | [adr/ADR-001.md](adr/ADR-001.md) |

---

## 12. Glossary
<!-- [GEN-04] Define acronyms and domain terms used in this document. -->

| Term | Definition |
|------|-----------|
| <term> | <definition> |
