flowchart LR
    User([End User / Customer]) -->|HTTPS| System[Your New System]
    Admin([Internal Operations]) -->|HTTPS / SSO| System
    System -->|REST API / TLS| Upstream[Upstream Core System]
    System -->|Async Events| Downstream[Downstream Consumer / SIEM]
