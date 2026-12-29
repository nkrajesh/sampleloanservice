flowchart LR
    User([End User]) -->|HTTPS| Gateway[API Gateway / ALB]

    subgraph System_Boundary [Your System Boundary]
        Gateway -->|REST / JWT| App[Spring Boot / Node.js Service]
        App -->|JDBC / TLS| DB[(Primary Database)]
        App -->|Cache| Redis[(Redis Cache)]
        App -->|Publish Event| Bus[EventBridge / SQS]
        Bus -->|Consume| Worker[Async Worker Service]
    end
