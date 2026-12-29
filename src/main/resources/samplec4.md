flowchart TB
    Internet((Internet / Corporate Network)) -->|HTTPS / WAF| ALB

    subgraph AWS_Region [AWS Region: us-east-1]
        subgraph VPC [Production VPC - 10.0.0.0/16]
            subgraph Public_Subnets [Public Subnets - Multi-AZ]
                ALB[Application Load Balancer]
            end

            subgraph Private_App_Subnets [Private App Subnets - Multi-AZ]
                ALB --> App1[App Container - AZ1]
                ALB --> App2[App Container - AZ2]
            end

            subgraph Private_Data_Subnets [Private Data Subnets - Multi-AZ]
                App1 --> DB_Primary[(Aurora Primary - AZ1)]
                App2 --> DB_Primary
                DB_Primary -.->|Sync Replication| DB_Standby[(Aurora Standby - AZ2)]
            end

            App1 -->|PrivateLink| VPCE[VPC Endpoints: Secrets Manager / SQS / S3]
        end
    end
