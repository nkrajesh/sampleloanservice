sequenceDiagram
    autonumber
    actor Team as Delivery Team (Lead / Architect)
    participant Repo as Central SAD Repo (Git)
    participant Bot as Automated Pre-Check
    participant ARB as Governance Board (ARB SMEs)
    participant Jira as Jira Initiative & ARB Ticket

    Team->>Repo: 1. Copy SAD-TEMPLATE.md, reference Enterprise ADRs, add C1/C2/Physical diagrams, NFRs & sizing
    Team->>Repo: 2. Open Pull Request (3+ business days before ARB) & link Jira ticket
    Repo->>Bot: 3. Run automated completeness & guardrail checks
    Bot-->>Team: Flag missing sections or policy gaps early
    Team->>ARB: 4. Present SAD in 30-minute ARB session
    ARB-->>Repo: 5. Log MoSCoW conditions (Must Have / Should Have) as PR review comments
    Team->>Repo: 6. Update SAD / reply to comments & resolve all Must Have items
    ARB->>Repo: 7. SME panel approves & merges PR
    Repo->>Jira: 8. Snapshot PDF attached to Jira; Production release gate cleared
