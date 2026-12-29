sad_id: "ARB-XXXX"
system_name: ""
jira_initiative: "INIT-XXXX"
jira_arb_ticket: "ARB-XXXX"
status: "Draft" # Draft | In Review | Conditional Approval | Approved | Superseded
arb_date: "YYYY-MM-DD"
enterprise_adrs_referenced:
• "ADR-0001"
authors:
• ""
sme_approvers:
enterprise_architect: ""
security_architect: ""
data_cloud_architect: ""
compliance_pci_sox: "N/A"

Solution Architecture Document (SAD): [System / Initiative Name]

Governance Shift-Left Notice: Complete this SAD before starting production build work. Teams may build and test in lower environments during review, but production release requires an Approved status (all Must Have conditions resolved and merged).

1. System Overview & Business Context

• Business Problem & Goal: What business capability is being built or changed, and why now?
• Scope (In-Scope / Out-of-Scope): Clear boundaries of what this initiative covers.
• Key Stakeholders & Contacts: Product Owner, Tech Lead, Solution Architect, Operations Owner.

2. Architecture Diagrams

(Use Mermaid or embedded versioned diagrams in Git)

2.1 C1 — System Context Diagram

(Shows the system, end users, and external upstream/downstream dependencies)

2.2 C2 — Container Diagram

(Shows applications, APIs, databases, event buses, and communication protocols)

2.3 Physical & Cloud Topology (AWS Region / AZ / Subnet)

• Region Strategy: Single-Region vs. Multi-Region (Active-Active / Active-Passive) and justification.
• Network Isolation: VPC layout, public vs. private subnets, ingress/egress controls.

3. Enterprise ADR Alignment & Project Decisions

• Referenced Enterprise ADRs: List applicable enterprise standards (e.g., ADR-0004: Event Streaming Standard) and confirm compliance or explain any requested exception.
• Project-Specific Key Decisions:

Decision ID	Decision Topic	Chosen Option	Alternatives Rejected & Why
DEC-01
	e.g., Primary Data Store	Aurora PostgreSQL	DynamoDB (complex relational reporting required)
DEC-02
			
3. Enterprise ADR Alignment & Project DecisionsExport to Sheets

4. Non-Functional Requirements (NFRs) & Performance


Category	Metric / Target (SLI / SLO)	Notes / Measurement
Availability
	e.g., 99.95% monthly	
Latency
	e.g., p95 < 200ms, p99 < 500ms	
Throughput
	e.g., 500 TPS peak	
Disaster Recovery
	RTO: < 1 hr / RPO: < 5 min	
Data Retention
	e.g., 7 years hot/cold archive	

4. Non-Functional Requirements (NFRs) & PerformanceExport to Sheets

5. Infrastructure Sizing & Cost Estimate

• Compute, Storage & Data Volume: Expected instance/container sizing, storage growth per year, and peak traffic assumptions.
• Estimated Monthly Run Cost: Dev/Test vs. Production breakdown and primary cost drivers.

6. Cybersecurity & Regulatory Compliance (PCI-DSS / SOX)

• Data Classification: Public / Internal / Confidential / PCI / SOX.
• Identity & Access Management (IAM): Authentication (Entra ID / OIDC), service-to-service auth, least-privilege roles.
• Encryption: At rest (KMS keys) and in transit (TLS 1.2/1.3).
• Audit Logging & Monitoring: Security event logging, SIEM integration, and SOX/PCI audit trails.

7. Operational Readiness (20-Factor Summary)

• Observability: Metrics, distributed tracing, alerting thresholds, and runbooks.
• Deployment & Rollback: CI/CD strategy, blue/green or canary rollout, and automated rollback triggers.

8. ARB Review Outcomes & MoSCoW Conditions

(Completed during/after the 30-minute ARB session. All Must Have items must be resolved in this PR before merge.)

Priority	Condition / Question	Owner	Resolution / PR Response	SME Sign-Off
Must Have
				Should Have
				Could Have
				Won't Have
				
8. ARB Review Outcomes & MoSCoW ConditionsExport to Sheets
