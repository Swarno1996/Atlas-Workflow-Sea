# GTM-08 Call outcome write-back

Dialer webhook to CRM. A contract guard throws on unknown statuses, repeated call ids are ignored, and every CRM write is planned in code and applied by one node.

**Function:** Sales / meetings and calls  
**Tool:** n8n  
**Trigger:** webhook  
**Apps:** DataTable, Slack  
**AI:** none  
**Credentials to create:** hubspotAppToken, slackApi  
**Checked:** unit and e2e

```mermaid
flowchart LR
    n0(["Dialer webhook"]):::trig
    n1[["Map outcome"]]:::code
    n2["Reply 200"]:::act
    n3["Ignore repeated call ids"]:::act
    n4["Config"]:::act
    n5[["Plan CRM writes"]]:::code
    n6{"Live run?"}:::dec
    n7["Apply to HubSpot"]:::act
    n8{"Side effect"}:::dec
    n9["Meeting booked"]:::act
    n10[("Suppress contact")]:::store
    n0 --> n1
    n1 --> n2
    n2 --> n3
    n3 --> n4
    n4 --> n5
    n5 --> n6
    n6 -->|yes| n7
    n7 --> n8
    n8 -->|notify| n9
    n8 -->|suppress| n10
    classDef trig fill:#efe5cf,stroke:#2a2018,color:#2a2018
    classDef dec fill:#fff8e8,stroke:#9a2a1c,color:#2a2018
    classDef code fill:#e6efe9,stroke:#2f5d50,color:#1d332c
    classDef store fill:#e9e4f2,stroke:#4b3d78,color:#2a2240
    classDef sub fill:#e3edf5,stroke:#2b4f6e,color:#1c3247
    classDef ai fill:#f6e7e1,stroke:#9a2a1c,color:#3d1a12
    classDef act fill:#ffffff,stroke:#6b5f50,color:#2a2018
```

## Credit

GTM-Atlas (MIT), built and tested with fixtures and an n8n end to end run. Original: https://github.com/Swarno1996/GTM-Atlas/tree/main/flows/gtm-08-call-outcome-write-back

License: MIT. Changes here: credential ids, pinned data and instance ids removed; nothing else.
