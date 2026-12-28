
 Identity and Access Management (IAM)

• Authentication & Federation: Specify how human users and services authenticate (e.g., OIDC, SAML, Microsoft Entra ID) and confirm zero hardcoded credentials or long-lived access keys.
• Least Privilege & Scoping: Define RBAC/ABAC roles, service accounts, and permission boundaries to ensure workloads only access required resources.
• Privileged Access: Detail MFA enforcement and separation of duties (four-eyes principle) for destructive or administrative actions.

2. Data Protection & Privacy

• Data Classification: Identify data sensitivity tiers (Public, Internal, Confidential, Restricted/PII/PCI) flowing through the system.
• Encryption at Rest & In Transit: Mandate TLS 1.2+ for all network traffic and strong encryption (e.g., KMS-managed keys) for databases, object storage, and queues.
• Secrets Management: Document how API keys, database passwords, and certificates are stored, rotated, and injected at runtime (e.g., AWS Secrets Manager, Vault) rather than stored in Git repositories.

3. Network & Infrastructure Security

• Segmentation & Isolation: Define VPC boundaries, private subnets, security groups, and Kubernetes network policies.
• Private Connectivity: Confirm that internal cloud service traffic uses private endpoints (e.g., VPC Endpoints / PrivateLink) instead of traversing public internet gateways.
• Perimeter Defense: Detail WAF rules, DDoS protection, API gateway throttling, and ingress/egress filtering.

4. Application & Supply Chain Security

• Threat Modeling: Include a lightweight threat model (such as STRIDE) mapped directly to the C4 Container diagram's trust boundaries.
• CI/CD & Artifact Integrity: Specify automated vulnerability scanning (SAST, DAST, SCA), container image signing, and branch protection rules in the deployment pipeline.
• Input Validation & Output Encoding: Confirm defenses against OWASP Top 10 risks (e.g., injection, broken object-level authorization).

5. Logging, Monitoring, & Incident Response

• Audit & Security Telemetry: Define what security events, data access logs, and API calls are captured and routed to the SIEM (e.g., Splunk) for real-time alerting.
• Log Integrity & Retention: Specify immutable log storage and retention periods to meet compliance and forensic investigation requirements.
• Blast Radius & Containment: Document how a compromised component or role can be isolated or revoked rapidly.

6. Compliance & Regulatory Alignment

• Applicable Frameworks: Note any regulatory obligations (e.g., PCI-DSS, SOX, HIPAA, GDPR) and map controls to those mandates.
• Third-Party & AI Risk: Document security vetting for external SaaS vendors, third-party APIs, or LLM/agentic integrations (such as prompt injection guardrails and data leakage prevention).
