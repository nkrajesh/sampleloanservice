## Cybersecurity, Compliance, & Threat Modeling

> **Instructions for Authors:** Complete all sections below prior to your ARB presentation. Map all trust boundaries, Cardholder Data Environment (CDE) boundaries, financial system scopes, and identity providers directly to your C4 Container diagram. If PCI-DSS or SOX does not apply, explicitly justify why the workload is out of scope.

### 1. Regulatory Scope (PCI-DSS & SOX)
* **PCI-DSS Scope & CDE Isolation:** State whether the system stores, processes, or transmits Primary Account Numbers (PAN) or Sensitive Authentication Data (SAD). Explain how the Cardholder Data Environment (CDE) is isolated from out-of-scope workloads (e.g., tokenization, hosted payment fields, dedicated accounts/VPCs).
* **SOX Financial Controls Scope:** Identify whether the system impacts financial reporting, general ledger data, billing accuracy, or revenue recognition. Detail how **Segregation of Duties (SoD)** is enforced between developers, deployment pipelines, and production data administrators.

### 2. Threat Model & Trust Boundaries
* **Trust Boundaries:** Identify every boundary where data crosses between different privilege or compliance zones (e.g., public internet to API Gateway, non-CDE to CDE, application pod to financial database).
* **Primary Threats & Mitigations:** Using STRIDE (Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service, Elevation of Privilege), describe the top 3–5 realistic attack vectors and the architectural controls mitigating each.

### 3. Identity, Authentication, & Authorization (IAM)
* **Human & Workload Authentication:** Explain how end users and machine-to-machine services authenticate (e.g., Entra ID, OIDC federation, mTLS). Confirm zero static credentials or long-lived access keys.
* **Authorization & Least Privilege:** Describe the RBAC/ABAC permission model, IAM roles, and service accounts. Confirm periodic access review readiness for SOX/PCI compliance.
* **Privileged & Destructive Operations:** Detail how administrative access, production database modifications, or destructive actions are restricted via MFA, step-up authentication, and four-eyes approval (preventing any single individual from both writing code and altering production financial data).

### 4. Data Protection, Cryptography, & Secrets Management
* **Data Classification & Minimization:** List the sensitivity tier of all data processed or stored (PAN/SAD, Financial/SOX, PII, Confidential) and confirm that sensitive authentication data (CVV/PIN) is never persisted post-authorization.
* **Encryption & Key Management:** Specify encryption in transit (TLS 1.2/1.3) and at rest (AES-256 via KMS customer-managed keys). Detail key rotation schedules and split-knowledge/dual-control key management required for PCI-DSS.
* **Secrets Lifecycle:** Explain where runtime secrets (API keys, DB credentials, certificates) are stored, how they are injected at runtime, and how they are rotated without code changes or repository exposure.

### 5. Network & Infrastructure Isolation
* **Network Segmentation:** Describe the VPC/subnet layout, security groups, firewalls, and Kubernetes network policies isolating CDE and SOX-scoped workloads from untrusted east-west or north-south traffic.
* **Private Service Connectivity:** Confirm how traffic to cloud services and internal dependencies stays off the public internet (e.g., VPC Endpoints, PrivateLink, private DNS) and detail strict egress allow-listing for CDE environments.
* **Perimeter & Abuse Controls:** Detail edge protections including WAF rules (required for public-facing PCI web apps), DDoS mitigation, rate limiting, and File Integrity Monitoring (FIM) on critical system binaries/configs.

### 6. Application & Software Supply Chain Security
* **Input Validation & OWASP Defenses:** Describe how untrusted inputs are validated and how common vulnerabilities (injection, broken object-level authorization, SSRF) are prevented.
* **Change Management & Deployment Integrity:** Document the CI/CD security and SOX change-control gates required before deployment (e.g., SAST, DAST, container image scanning, SCA checks, signed artifacts, peer-reviewed pull requests, and enforced branch protection rules).

### 7. Audit Logging, Monitoring, & Incident Containment
* **Tamper-Proof Audit Trail (PCI Req 10 & SOX):** Specify which authentication, privilege elevation, configuration changes, and data-access events are logged. Confirm logs include user ID, timestamp, event type, and outcome, and are stored in immutable, append-only storage routed to the central SIEM.
* **Log Retention & Alerting:** Confirm retention periods (e.g., at least 12 months with 3 months immediately available for PCI-DSS; multi-year retention for SOX) and automated alerting for anomalous access or FIM changes.
* **Blast Radius & Incident Containment:** Explain how a compromised credential, container, or external integration can be rapidly isolated or revoked without disrupting unrelated systems.
