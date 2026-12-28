## Cybersecurity & Compliance (MoSCoW Governance Tiers)

> **Instructions for Authors & Security SMEs:** Complete the prompts under each tier prior to the ARB session. Map all Cardholder Data Environment (CDE) boundaries, financial system scopes, and trust boundaries directly to your C4 Container diagram.
> * **Must Have (Go-Live Blockers):** Mandatory controls required for ARB approval or before production traffic/data is permitted.
> * **Should Have (Conditional Approval):** Required controls with a tracked remediation date (typically within 30–90 days post-launch) if accepted as temporary risk.
> * **Could Have (Defense-in-Depth):** Recommended hardening items that do not block approval.
> * **Won't Have (Explicit Exclusions):** Out-of-scope controls or rejected patterns (e.g., prohibited data storage) documented for audit clarity.

---

### 1. Must Have (Mandatory Blockers for Production Approval)
*Failure to satisfy these controls results in ARB rejection or a hard pre-production gate.*

* **Regulatory Scope & CDE/SOX Isolation:**
  * *Prompt:* Confirm whether the system touches Primary Account Numbers (PAN), Sensitive Authentication Data (SAD), or SOX financial reporting/ledger data. Detail how the Cardholder Data Environment (CDE) is strictly segmented (e.g., dedicated VPCs/accounts, tokenization) and confirm CVV/PIN data is never persisted.
* **Zero Static Secrets & Strong Authentication:**
  * *Prompt:* Confirm zero hardcoded credentials in Git or container images. Document how human users and machine workloads authenticate (e.g., Entra ID, OIDC federation, mTLS) and verify MFA enforcement on all administrative and CDE access.
* **SOX Segregation of Duties (SoD) & Change Integrity:**
  * *Prompt:* Explain how developers are prevented from deploying unreviewed code or modifying production financial data directly (e.g., peer-reviewed PRs, enforced branch protection, automated CI/CD gates, and four-eyes approval for destructive/production DB actions).
* **Encryption in Transit & At Rest:**
  * *Prompt:* Specify TLS 1.2/1.3 for all external and internal network flows and strong encryption (e.g., KMS customer-managed keys) for databases, object storage, and backups containing PAN, PII, or financial records.
* **Network Segmentation & Private Connectivity:**
  * *Prompt:* Detail VPC subnets, security groups, and Kubernetes network policies isolating CDE/SOX workloads. Confirm cloud service traffic uses private endpoints (e.g., VPC Endpoints / PrivateLink) with strict egress allow-listing.
* **Tamper-Proof Audit Logging (PCI Req 10 & SOX):**
  * *Prompt:* Confirm that all authentication, privilege escalation, configuration changes, and data access events are routed to immutable storage and the central SIEM with user ID, timestamp, and outcome.

---

### 2. Should Have (Conditional Approval Items — Post-Launch SLA)
*Gaps here may receive **Conditional Approval** during ARB review if accompanied by a Jira remediation ticket and target completion date.*

* **Automated CI/CD Security Gates & Image Signing:**
  * *Prompt:* Document SAST, DAST, dependency scanning (SCA), container vulnerability scanning, and cryptographic image signing in the deployment pipeline. Note any temporary manual exceptions.
* **Perimeter WAF & File Integrity Monitoring (FIM):**
  * *Prompt:* Detail WAF rule sets protecting public-facing web applications (PCI requirement) and FIM alerting on critical system binaries, configurations, and financial application files.
* **Automated Secret & Key Rotation:**
  * *Prompt:* Describe automated rotation schedules for database credentials, API keys, and KMS encryption keys (including dual-control/split-knowledge procedures for PCI keys) without requiring service downtime.
* **Periodic Access Review & SIEM Alerting Rules:**
  * *Prompt:* Confirm RBAC/ABAC roles are structured for quarterly SOX/PCI user access recertification and specify custom SIEM alerts for anomalous data queries or failed privilege elevations.

---

### 3. Could Have (Defense-in-Depth Enhancements)
*Opportunistic security improvements that strengthen posture without blocking delivery.*

* **Runtime Workload Protection & Egress Proxying:**
  * *Prompt:* Note any plans for eBPF/runtime behavioral monitoring, mutual TLS (mTLS) service mesh enforcement across all internal microservices, or fine-grained domain-level egress proxies.
* **Automated Chaos & Incident Containment Drills:**
  * *Prompt:* Describe automated runbooks for rapid credential revocation, pod quarantine, or blast-radius isolation during security incidents.

---

### 4. Won't Have (Explicitly Out of Scope / Prohibited Patterns)
*Document what this architecture intentionally avoids to reduce compliance scope and audit surface.*

* **Compliance & Risk Exclusions:**
  * *Prompt:* Explicitly list what this service will **not** handle or permit (e.g., *"Will not store raw PAN or SAD; handled entirely via third-party hosted tokenization,"* *"Will not expose direct database ports to corporate networks,"* or *"Will not allow long-lived IAM user access keys"*).
