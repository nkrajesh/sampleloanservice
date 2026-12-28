---
arb_id: ARB-XXXX
title: "[Short Architectural Title]"
status: Draft # Draft | In Review | Conditionally Approved | Approved | Executive Override
domain: "[e.g., Payments / Core Ledger]"
service_tier: "Tier 1" # Tier 0 | Tier 1 | Tier 2 | Tier 3
jira_initiative: "PROJ-XXXX"
target_release_date: "YYYY-MM-DD"
compliance_scope: "None" # PCI-DSS | SOX | PII / Confidential | None
---

# ARB-XXXX: [Short Architectural Title]

> **Metadata Note:** Update the YAML block at the very top of this file (`---` lines). GitHub renders it automatically as a searchable metadata table, and `docs/INDEX.md` uses it to catalog approved ADRs.

---

## 1. System Overview

### 1.1 Key Contacts

| Role | Name | Email / Handle | Team / Department |
| :--- | :--- | :--- | :--- |
| **Product Owner (PO)** | | | |
| **Solution / Lead Architect** | | | |
| **Engineering Manager / Tech Lead** | | | |
| **Security Champion / AppSec Contact** | | | |

### 1.2 Business Capabilities & Scope
* **Problem Statement & Business Goal:** *Describe the business driver, customer impact, and core capabilities being delivered.*
* **In-Scope Systems:** *List the primary services, APIs, and data stores introduced or modified.*
* **Out-of-Scope:** *Explicitly state what is excluded from this initiative.*

### 1.3 Change History (Previous Jira Initiatives for ARB)
*List prior ARB-reviewed initiatives that established or modified this system's baseline architecture.*

| Date | Jira Initiative | Previous ARB ID | Summary of Change |
| :--- | :--- | :--- | :--- |
| `YYYY-MM-DD` | `PROJ-1001` | `ARB-0102` | *Initial service launch on EKS* |

### 1.4 ARB Approval History
*Maintained as a permanent audit log of ARB decisions for this architecture.*

| ARB Date | Jira / ARB Ticket | Decision | Approving Authority | Notes / Override Reason |
| :--- | :--- | :--- | :--- | :--- |
| `YYYY-MM-DD` | `ARB-XXXX` | `Pending` | | |

---

## 2. Logical Architecture (C1 & C2)

> **Instructions:** Provide C4 Level 1 (System Context) and Level 2 (Container) diagrams using Mermaid syntax (or link `.svg`/`.png` files in `docs/assets/`). Clearly label trust boundaries, external integrations, and data flows.

### 2.1 C1: System Context Diagram
*Show how the system interacts with end users, internal enterprise platforms, and external third-party systems.*

```mermaid
flowchart LR
    User([End User / Customer]) -->|HTTPS| System[Target System]
    System -->|REST / TLS 1.3| ExtVendor[External Vendor / SaaS]
    System -->|Events| CorePlatform[Internal Enterprise Platform]
```

### 2.2 C2: Container Diagram
*Show applications, microservices, API gateways, databases, caches, and message brokers inside the system boundary.*

```mermaid
flowchart TB
    Client([Web / Mobile Client]) -->|HTTPS / OIDC| APIGW[API Gateway]
    subgraph TrustBoundary [Application Trust Boundary]
        APIGW -->|mTLS / REST| AppSvc[Core Application Service]
        AppSvc -->|TLS 1.3| PrimaryDB[(Primary Database)]
        AppSvc -->|Async Events| Broker[Event Bus / Queue]
    end
```

### 2.3 Key Data Flows & Integration Contracts
* **Synchronous Flows (REST / gRPC):** *Describe protocols, payload formats, and latency expectations.*
* **Asynchronous Flows (Events / Queues):** *Describe topics, schemas, retry behavior, and dead-letter queues (DLQs).*

---

## 3. Physical Architecture (C4 Deployment — AWS Regions, AZs, & Topology)

> **Instructions:** Detail the concrete AWS deployment topology, including accounts, regions, Availability Zones (AZs), VPCs, subnets, and private connectivity.

### 3.1 AWS Deployment Topology Diagram

```mermaid
flowchart TB
    subgraph AWSRegion [AWS Region: us-east-1]
        subgraph VPC [Production VPC - Private Subnets]
            subgraph AZ1 [Availability Zone A]
                EKS1[EKS Worker / ECS Task]
                DBPrimary[(RDS Primary)]
            end
            subgraph AZ2 [Availability Zone B]
                EKS2[EKS Worker / ECS Task]
                DBStandby[(RDS Multi-AZ Standby)]
            end
            VPCE[VPC Interface / Gateway Endpoints]
        end
    end
    EKS1 & EKS2 --> VPCE
    EKS1 & EKS2 --> DBPrimary
    DBPrimary -.->|Sync Replication| DBStandby
```

### 3.2 Regional & Network Placement Details
* **AWS Account(s) & Environment Strategy:** *Specify account separation (Non-Prod vs. Prod, CDE vs. Non-CDE).*
* **Region & Availability Zone (AZ) Layout:** *State primary region (e.g., `us-east-1`), multi-AZ distribution, and whether DR uses a secondary region (e.g., `us-west-2`).*
* **Subnet & Component Placement:**
  * **Public Subnets:** *Only edge load balancers / NAT Gateways (if required).*
  * **Private Application Subnets:** *Compute workloads (EKS pods, ECS tasks, Lambda).*
  * **Isolated Data Subnets:** *Databases, caches, and internal state stores (zero direct internet routing).*
* **Private Service Connectivity:** *Confirm usage of AWS VPC Endpoints (Gateway Endpoints for S3/DynamoDB; PrivateLink Interface Endpoints for SQS, SNS, Secrets Manager, KMS).*

---

## 4. Infrastructure Requirement Design & Sizing

### 4.1 Compute, Storage, & Network Sizing

| Component | AWS Service / Instance Type | Baseline Sizing | Peak / Auto-Scaling Max | Storage & IOPS |
| :--- | :--- | :--- | :--- | :--- |
| **API / App Compute** | *e.g., EKS / m6i.large* | *2 pods across 2 AZs* | *10 pods (CPU > 70%)* | *Ephemeral* |
| **Database** | *e.g., Aurora PostgreSQL* | *db.r6g.large (Multi-AZ)* | *Read replica auto-scale* | *500 GB GP3 / 6000 IOPS* |
| **Messaging / Cache** | *e.g., SQS / ElastiCache* | *cache.r6g.large* | *Cluster mode* | *N/A* |

### 4.2 Estimated Monthly Cloud Cost
* **Estimated Steady-State Monthly Cost:** `$X,XXX / month`
* **Peak / Growth Projection (12 Months):** `$X,XXX / month`
* **Cost Optimization Controls:** *Note Reserved Instances/Savings Plans, S3 lifecycle policies, and required AWS resource tags (`owner`, `environment`, `cost-center`, `project`, `department`).*

---

## 5. 20-Factor Cloud-Native Readiness Checklist (12-Factor + 8 Enterprise Factors)

> **Instructions:** Verify alignment with all 20 factors. Explain how each factor is satisfied or document any intentional exception.

### Core 12 Factors
1. **Codebase:** *Single Git repo tracked in version control with multiple immutable deploys.*
2. **Dependencies:** *Explicitly declared and isolated (e.g., `pom.xml`, `package.json`, container image).*
3. **Config:** *Environment-specific config externalized from code (no hardcoded environment URLs).*
4. **Backing Services:** *Databases, queues, and caches treated as attached resources via connection strings/endpoints.*
5. **Build, Release, Run:** *Strict separation between CI build stage, release artifact tagging, and runtime execution.*
6. **Processes:** *Stateless application processes; persistent state stored strictly in backing databases/caches.*
7. **Port Binding:** *Self-contained services exporting HTTP/gRPC via explicit port binding.*
8. **Concurrency:** *Horizontal scaling via stateless process/pod replication rather than vertical-only threading.*
9. **Disposability:** *Fast startup and graceful shutdown (`SIGTERM` handling, draining in-flight requests).*
10. **Dev/Prod Parity:** *Consistent container images, backing service versions, and IAM patterns across environments.*
11. **Logs:** *Event streams written to `stdout`/`stderr` and routed to centralized logging without local disk reliance.*
12. **Admin Processes:** *One-off migration or maintenance tasks run as isolated, audited jobs using the same codebase.*

### +8 Enterprise Architectural Factors
13. **Observable:** *Distributed tracing (OpenTelemetry), structured JSON logs, and golden-signal metrics exposed.*
14. **Schedulable:** *Supports automated container/job scheduling, cron orchestration, and workload placement constraints.*
15. **Upgradeable:** *Zero-downtime rolling/blue-green deployments and backward-compatible schema migrations.*
16. **Auditable:** *Immutable audit trails for all data access, admin changes, and API mutations.*
17. **Securable:** *Zero-trust networking, federated identity (OIDC/IAM roles), encryption, and automated vulnerability scanning.*
18. **Measurable:** *Business KPIs and technical SLIs instrumented to validate value and system health.*
19. **Operational:** *Health checks (`/health`, `/ready`), automated alerting, runbooks, and self-healing recovery configured.*
20. **Resilient / Fault-Tolerant:** *Circuit breakers, timeouts, retries with jitter, and graceful degradation on dependency failure.*

---

## 6. Cybersecurity & Compliance Requirements (MoSCoW & PCI/SOX)

> **Instructions:** Address all prompts below. Map trust boundaries and Cardholder Data Environment (CDE) / SOX boundaries directly to Sections 2 and 3.

### 6.1 Must Have (Mandatory Blockers for Production Approval)
* **Regulatory Scope (PCI-DSS & SOX):** *State whether PAN/SAD or SOX financial reporting data is processed. Explain CDE isolation (tokenization, dedicated VPC/account) and SOX Segregation of Duties (SoD) preventing developers from altering production financial data.*
* **Data at Rest & Encryption Requirements:** *Confirm AES-256 encryption at rest using AWS KMS Customer-Managed Keys (CMKs) for all databases, S3 buckets, EBS volumes, and queues, including key rotation policies.*
* **Data in Transit (TLS 1.3):** *Mandate TLS 1.3 (minimum TLS 1.2 for legacy external partners) for all north-south and east-west traffic; document certificate management (ACM / mTLS).*
* **Component Placement & Network Isolation:** *Confirm compute and databases reside in private/isolated subnets with least-privilege Security Groups, NACLs, and VPC Endpoints (no public IPs on backend workloads).*
* **Identity, Secrets, & Zero Static Keys:** *Confirm authentication via Entra ID / OIDC / IAM Roles, zero secrets in Git, and runtime secret injection via AWS Secrets Manager.*
* **Tamper-Proof Audit Logging:** *Confirm authentication, privilege elevation, and data-access events are logged to immutable storage and routed to the central SIEM.*

### 6.2 Should Have (Conditional Approval — Post-Launch SLA)
* **CI/CD Security Gates:** *SAST, DAST, SCA dependency scanning, container image scanning, and signed artifacts.*
* **Perimeter & Runtime Controls:** *WAF rules on public endpoints, API rate limiting, and File Integrity Monitoring (FIM) where required.*

### 6.3 Could Have & Won't Have
* **Could Have (Enhancements):** *e.g., Service mesh mTLS everywhere, automated credential quarantine runbooks.*
* **Won't Have (Explicit Exclusions):** *e.g., Will not persist raw CVV/PAN; will not use static IAM user access keys.*

---

## 7. Non-Functional Requirements (NFRs by Service Tier)

### 7.1 Service Criticality Tier & Regional Strategy
* **Assigned Tier:** `[ ] Tier 0 (Mission Critical)` | `[ ] Tier 1 (Business Critical)` | `[ ] Tier 2 (Standard)` | `[ ] Tier 3 (Internal / Batch)`
* **Regional Deployment Justification:** *Explain why **Single-Region (Multi-AZ)** or **Multi-Region (Active-Active / Active-Passive)** was chosen based on the tier's RTO/RPO targets and cost trade-offs.*

### 7.2 Availability, Resilience, & Recovery Targets (SLA / SLO / SLI)

| Metric | Target | Measurement / SLI Definition |
| :--- | :--- | :--- |
| **Availability SLA (External Commitment)** | *e.g., 99.9%* | *Contractual uptime commitment* |
| **Availability SLO (Internal Target)** | *e.g., 99.95%* | *Successful HTTP 2xx/3xx responses / total valid requests* |
| **RTO (Recovery Time Objective)** | *e.g., < 1 hour* | *Max time to restore service after regional/AZ outage* |
| **RPO (Recovery Point Objective)** | *e.g., < 5 minutes* | *Max acceptable data loss window via automated backups/replication* |

### 7.3 Performance & Capacity Requirements
* **Latency SLOs:** *p50: `< XX ms` | p95: `< XX ms` | p99: `< XX ms`*
* **Throughput & Concurrency:** *Baseline RPS: `XX req/sec` | Peak Burst RPS: `XX req/sec`*
* **Data Volume & Growth:** *Initial storage: `XX GB` | Annual growth rate: `XX%` | Data retention/archival policy: `XX years`*

---

## 8. Architecture Decision Records (ADR) & Design Patterns

### 8.1 Core Architectural Decisions & Patterns Applied
* **Key Patterns Used:** *e.g., Event-Driven Outbox Pattern, CQRS, Circuit Breaker, API Gateway Offloading, Tokenization.*
* **Decision Summary:** *Summarize the major technical choices made (database engine, messaging protocol, compute platform) and why they fit the requirements.*

### 8.2 Alternatives Evaluated (Minimum 2 Required)

| Option | Description | Pros | Cons / Why Rejected |
| :--- | :--- | :--- | :--- |
| **Option A (Chosen)** | *e.g., Aurora PostgreSQL + SQS* | *Strong ACID, native Multi-AZ, low ops overhead* | *Higher baseline cost than serverless* |
| **Option B (Rejected)** | *e.g., DynamoDB Single-Table* | *Sub-10ms latency, serverless scaling* | *Complex relational reporting & SOX query needs* |
| **Option C (Rejected)** | *e.g., Self-managed EC2 DB* | *Full OS control* | *High patching/PCI compliance burden* |

---

## 9. Delivery & Operational Readiness

### 9.1 Deployment & Release Strategy
* **CI/CD & Rollout Method:** *e.g., Blue/Green, Canary deployment, Feature Flags, automated rollback triggers.*
* **Database & Schema Migration Plan:** *Confirm backward-compatible expand/contract migrations with zero downtime.*

### 9.2 Observability, Alerting, & Runbooks
* **Dashboards & Alerts:** *Link to monitoring dashboards and critical alerts (latency, error rate, queue depth, cert expiration).*
* **Operational Runbooks:** *Link to incident triage, DR failover, and secret rotation runbooks.*
* **Support & Escalation Model:** *Define Tier 1/2/3 on-call ownership post-launch.*

---

## ARB Review Conditions & Sign-Off

* **ARB Session Date:** `YYYY-MM-DD`
* **Initial Decision:** `[ ] Approved` | `[ ] Conditionally Approved` | `[ ] Deferred` | `[ ] Executive Override`

### 1. MoSCoW Conditions & Resolution Log

| Priority | Condition / Comment | Raised By (SME) | Architect Resolution / Evidence | SME Sign-Off |
| :--- | :--- | :--- | :--- | :--- |
| **Must Have** | | `@sme-handle` | | `[ ] Approved` |
| **Should Have** | | `@sme-handle` | | `[ ] Approved` |

### 2. Core SME & Approving Authority Sign-Off

| Governance Role | Reviewer Name | Status | Date |
| :--- | :--- | :--- | :--- |
| **Enterprise Architect (Chair)** | | `Pending` | |
| **Cybersecurity Architect** | | `Pending` | |
| **Data / Cloud Architect** | | `Pending` | |
| **Compliance (If PCI/SOX)** | | `N/A` | |
| **Final Approving Authority (Merge / Override)** | | `Pending` | |
