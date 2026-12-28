adr_id: ADR-XXXX
title: "[Short Title of Significant Architectural Change]"
status: Proposed # Proposed | Accepted | Approved with Conditions | Deferred | Rejected
jira_ticket: "[ARB-XXX]"
presenting_team: "[Team Name]"
date: YYYY-MM-DD
sme_reviewers:
architecture: "[Name / Handle]"
security: "[Name / Handle]"
database: "[Name / Handle]"


ADR-XXXX: [Short Title of Significant Architectural Change]


1. Executive Summary & Business Context

• Problem Statement: What business or technical problem are we solving, and why now?
• Scope of Change: Summary of what is being introduced, modified, or retired.
• Trigger for ARB Review: (Check all that apply)
	• [ ] Net-new technology, cloud service, database, or third-party vendor
	• [ ] Cross-domain API, shared event stream, or core platform dependency
	• [ ] Security, authN/authZ, network boundary, or regulated data (PII/PCI/PHI) change
	• [ ] High blast-radius or hard-to-reverse architectural decision

2. Architecture Diagrams (Logical & Physical)

(Embed Mermaid/PlantUML code or attach high-resolution diagram links from Jira/Confluence/Structurizr.)

2.1 Logical Architecture — C4 Level 1 (System Context)

Show the system as a box in the center, surrounded by its users (personas) and the external/internal systems it interacts with.
• [Insert C4 Level 1 Diagram]

2.2 Logical Architecture — C4 Level 2 (Container Diagram)

Zoom into the system boundary to show applications, microservices, data stores, message brokers, and communication protocols (e.g., REST, gRPC, Kafka).
• [Insert C4 Level 2 Diagram]

2.3 Physical & Deployment Architecture

Show runtime infrastructure topology: cloud accounts/VPCs, availability zones, Kubernetes/EKS clusters, load balancers, managed databases, and network/firewall boundaries.
• [Insert Physical Deployment Diagram]

3. Regional Strategy & Justification (Single-Region vs. Multi-Region)

• Selected Topology: [Single-Region Multi-AZ | Active-Passive Multi-Region | Active-Active Multi-Region]
• Primary Region(s): [e.g., us-east-1 (Primary), us-west-2 (DR)]
• Architectural Justification:
	• Why this topology? Explain how this choice aligns with business criticality, user latency requirements, data residency laws, and operational complexity.
	• If Single-Region: Document the accepted risk of a full regional outage and how backups/snapshots are replicated cross-region if required.
	• If Multi-Region: Detail data replication strategy (synchronous vs. asynchronous), conflict resolution, and DNS/traffic failover mechanics.

4. Non-Functional Requirements (NFRs — SLIs, SLOs & Resilience)


Metric / Category	Target / Specification	Measurement & Validation Approach
Availability SLO
	e.g., 99.95% monthly uptime	Synthetic probes & API gateway 5xx error budget
Latency SLIs
	e.g., p95 < 150ms, p99 < 400ms	OpenTelemetry / APM distributed tracing
Throughput / Scale
	e.g., 500 RPS steady, 2,000 RPS peak	Load testing (k6/JMeter) prior to prod cutover
Recovery Time Objective (RTO)
	e.g., < 15 minutes	Automated failover / IaC rebuild runbook
Recovery Point Objective (RPO)
	e.g., < 5 minutes (or 0 for zero data loss)	Point-in-time DB recovery / cross-region replication
Data Retention & Archival
	e.g., 90 days hot, 7 years cold archive	Automated lifecycle policies & DB partitioning

4. Non-Functional Requirements (NFRs — SLIs, SLOs & Resilience)Export to Sheets

5. Cyber Security & Compliance Requirements

• Data Classification: [Public | Internal | Confidential | Restricted (PII / PCI / PHI)]
• Identity, Authentication & Authorization:
	• User-to-Service: (e.g., OIDC / OAuth 2.0 via corporate IdP)
	• Service-to-Service: (e.g., mTLS, AWS IAM roles / IRSA, short-lived tokens)
• Encryption & Secrets Management:
	• In Transit: TLS 1.2+ / mTLS enforced across all hops.
	• At Rest: KMS customer-managed keys (CMK) for databases, object storage, and queues.
	• Secrets Handling: Stored in AWS Secrets Manager / Vault with automated rotation; zero hardcoded secrets in Git.
• Network & Perimeter Controls: Private subnets for compute/data tiers, security group least-privilege rules, WAF/API Gateway rate limiting.
• Auditability & Logging: Immutable audit trails, security event forwarding to SIEM, and PII masking in application logs.

6. Cost Estimation & FinOps Impact

• Estimated Monthly Run Rate (Steady State): $X,XXX / month
• Primary Cost Drivers: (e.g., Compute nodes, managed DB instance size/IOPS, cross-AZ/cross-region data transfer, third-party licensing)
• Cost Optimization Guardrails: Auto-scaling policies, reserved/savings plan eligibility, storage tiering, and budget alerts configured.

7. Alternative Designs Considered

Document at least 1–2 viable alternatives evaluated before selecting the proposed architecture.

Option A: [Alternative Architecture Name]

• Summary: Brief description of how this approach would work.
• Pros: Key benefits (e.g., lower initial cost, simpler setup).
• Cons / Trade-offs: Key drawbacks (e.g., scaling bottlenecks, vendor lock-in, higher operational burden).
• Reason for Rejection: Clear explanation of why this option was not chosen.

Option B: [Alternative Architecture Name]

• Summary: Brief description of how this approach would work.
• Pros: Key benefits.
• Cons / Trade-offs: Key drawbacks.
• Reason for Rejection: Clear explanation of why this option was not chosen.

8. ARB Review Outcome & MoSCoW Action Plan

(Completed by the ARB Cross-Discipline SMEs during/immediately after the live presentation.)
• Final Decision: [Approved | Approved with MoSCoW Conditions | Deferred | Not Approved]
• SME Sign-Offs:
	• Enterprise / Solution Architect: [Approved / Conditional]
	• Security Architect: [Approved / Conditional]
	• Database / Data Architect: [Approved / Conditional]

MoSCoW Conditions & Follow-Up Statement

• Must Have (Blocking before Production):
	• (e.g., Must enforce mTLS between Service A and Service B; must add composite index on customer_id + created_at before load test.)
• Should Have (High Priority — Current Release Cycle):
	• (e.g., Should add automated synthetic canary checks for the failover endpoint.)
• Could Have (Nice to Have / Future Optimization):
	• (e.g., Could evaluate read-replica caching if read traffic exceeds 3,000 RPS.)
• Won't Have (Explicitly Out of Scope for This Phase):
	• (e.g., Active-active multi-region writes are out of scope for v1.)
