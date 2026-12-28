An automated Shift-Left ARB workflow connects Jira intake rules to a multi-agent pre-review pipeline that evaluates the team's Git-based ADR before the live 30-minute SME session.
This end-to-end flow eliminates manual triage and ensures architects receive automated feedback as soon as they submit their ADR.

End-to-End Automated ARB Workflow

Show Code
Download diagram SVG

Step 1: PO Creates Jira Initiative with Triage Questions

When a Product Owner (PO) creates a Jira Initiative, a mandatory "Architectural Triage" tab or form captures high-level scope signals without requiring deep technical design:
• Data & Compliance: Does this touch PCI-DSS (cardholder data), SOX (financial reporting), or Restricted PII? (Yes/No)
• System Boundaries: Does this introduce a new microservice, database, external third-party vendor, or public endpoint? (Yes/No)
• Topology & Scale: Does this require multi-region deployment, cross-account networking, or significant cloud cost increases? (Yes/No)
• AI / Agentic Capabilities: Does this introduce LLMs, autonomous agents, or external tool integrations? (Yes/No)

Step 2: Automated ARB Gate & Child Ticket Creation

A Jira Automation rule runs on Issue Created (and Field Value Changed for the triage fields):
1. Condition: If any of the triage answers equal Yes (or if estimated story points/budget exceed a threshold).
2. Action 1 (Flag Initiative): Set a custom field ARB Required = Yes on the Initiative and block transition to In Development until the linked ARB ticket reaches Approved or Conditionally Approved.
3. Action 2 (Spawn ARB Ticket): Automatically create a linked child issue of type ARB Review assigned to the delivery team's Tech Lead/Architect.
4. Action 3 (Inject Template): Populate the ARB ticket description with a checklist containing:
	• Link to the standard Markdown ADR template in Git (/docs/adr/ADR-XXXX-title.md).
	• Reminder of the 3-business-day SLA prior to the ARB calendar slot.
	• Required sections: C4 Context/Container Mermaid diagrams, regional topology, NFRs (SLIs/SLOs/RTO/RPO), MoSCoW Security/PCI/SOX prompts, and cost estimate.

Step 3: Architect Submits the ADR

The team's architect completes the Markdown ADR in their repository, opens a Pull Request (or merges to a review branch), pastes the ADR URL into the Jira ARB Review ticket, and transitions the ticket status to Submitted for Pre-Review.

Step 4: AI Multi-Agent Pre-Review Pipeline

Transitioning the Jira ticket triggers a webhook (e.g., to GitHub Actions, AWS EventBridge, or a Python/LangGraph orchestrator) that runs a Pre-Review Supervisor Agent paired with domain-specific SME agents.

1. Modular skills.md Definitions

Each SME domain has a version-controlled Markdown instruction file (skills.md) maintained by your human SMEs:
• skills/security-pci-sox.md: Rules for validating CDE segmentation, SOX Segregation of Duties, zero static secrets, KMS encryption, and PCI Req 10 audit logging.
• skills/c4-and-topology.md: Rules verifying that C4 Context and Container diagrams exist, trust boundaries are explicitly labeled, and single- vs. multi-region choices align with stated RTO/RPO targets.
• skills/data-and-nfr.md: Rules checking database choice justification, backup/failover strategy, and concrete SLI/SLO metrics.
• skills/completeness-and-cost.md: Rules verifying that at least two alternative designs were evaluated and a monthly cloud cost estimate is included.

2. MCP Tools Available to the Agents

The agents invoke standardized tools (e.g., via Model Context Protocol servers) to inspect the actual artifacts rather than hallucinating:
• git_read_adr(repo, path, branch): Fetches the raw Markdown ADR and linked diagram files.
• validate_mermaid_syntax(diagram_block): Parses C4 Mermaid blocks to ensure valid syntax and checks for required nodes/boundaries.
• jira_get_initiative_context(issue_key): Reads the original PO triage answers to cross-check consistency (e.g., if the PO marked PCI = Yes, the agent verifies the ADR's PCI section isn't marked N/A).
• jira_post_comment(issue_key, markdown_report) & github_post_pr_review(repo, pr_number, comments): Publishes actionable feedback directly where engineers work.

Step 5: Automated Feedback & Pre-ARB Remediation

Within minutes of submission, the AI orchestrator posts a structured Pre-ARB Readiness Report on both the Jira ticket and the GitHub PR:
• Readiness Score / Gate Check: Flags missing sections or mismatches with the PO's initial triage answers (e.g., "PO indicated SOX scope, but Section 3 does not explain deployment Segregation of Duties").
• Draft MoSCoW Findings: Lists potential Must Have blockers and Should Have items so the architect can fix them before the 30-minute meeting.
• Auto-Bounce Option: If critical sections (like C4 diagrams or NFRs) are completely missing, Jira Automation can automatically move the ticket back to Needs Revision before consuming human SME time.

Step 6: Focused 30-Minute Human ARB Session

When the 3-business-day window closes and the live ARB begins, human SMEs (Enterprise Architecture, Security, Data) review the ADR + the AI Pre-Review Summary. Instead of spending 20 minutes hunting for missing details, the panel focuses entirely on architectural trade-offs, risk acceptance, and final MoSCoW conditional approval sign-off.
If you'd like to build out the next piece of this setup, I can provide:
A sample skills/security-pci-sox.md file written specifically to grade your MoSCoW ADR templateThe Jira Automation rule logic (triggers, smart values, and JQL conditions) for spawning the ARB ticketA Python/LangGraph orchestrator blueprint showing how the supervisor agent loads skills.md files and calls Git/Jira tools
Sponsored
Jira Automation Tool for Workflows
ScriptRunner for Jira provides Groovy scripting, custom workflows, and automated behaviors for Jira Cloud with a 30-day free trial.
Atlassian
https://marketplace.atlassian.com
Jira Automation Made Easy - Automate Your Jira Workflow
Automate Tasks & Issue Management in Jira like never before. Readymade or Custom Scripts.
Jira Service Management
Jira Apps & Integrations
AI can make mistakes, so double-check responses. Conversations aren't shared with advertisers, and they don't control AI responses.
