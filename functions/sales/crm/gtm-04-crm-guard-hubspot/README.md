# GTM-04 CRM guard (HubSpot)

Sub-workflow. The only place that writes companies and contacts. Suppression first, then lookup by domain and email, then create or update, never duplicate.

**Function:** Sales / crm  
**Tool:** n8n  
**Trigger:** executeWorkflowTrigger  
**Apps:** DataTable  
**AI:** none  
**Credentials to create:** hubspotAppToken  
**Checked:** unit and e2e

```mermaid
flowchart LR
    n0(["Start"]):::trig
    n1[("Check suppression")]:::store
    n2["Search company by domain"]:::act
    n3["Search contact by email"]:::act
    n4[["Plan writes"]]:::code
    n5{"Write?"}:::dec
    n6{"New company?"}:::dec
    n7["Create company"]:::act
    n8[["Company id"]]:::code
    n9["Upsert contact"]:::act
    n10["Associate contact and company"]:::act
    n11[["Result"]]:::code
    n12[["Skipped"]]:::code
    n0 --> n1
    n1 --> n2
    n2 --> n3
    n3 --> n4
    n4 --> n5
    n5 -->|yes| n6
    n5 -->|no| n12
    n6 -->|yes| n7
    n6 -->|no| n8
    n7 --> n8
    n8 --> n9
    n9 --> n10
    n10 --> n11
    classDef trig fill:#efe5cf,stroke:#2a2018,color:#2a2018
    classDef dec fill:#fff8e8,stroke:#9a2a1c,color:#2a2018
    classDef code fill:#e6efe9,stroke:#2f5d50,color:#1d332c
    classDef store fill:#e9e4f2,stroke:#4b3d78,color:#2a2240
    classDef sub fill:#e3edf5,stroke:#2b4f6e,color:#1c3247
    classDef ai fill:#f6e7e1,stroke:#9a2a1c,color:#3d1a12
    classDef act fill:#ffffff,stroke:#6b5f50,color:#2a2018
```

## Credit

GTM-Atlas (MIT), built and tested with fixtures and an n8n end to end run. Original: https://github.com/Swarno1996/GTM-Atlas/tree/main/flows/gtm-04-crm-guard-hubspot

License: MIT. Changes here: credential ids, pinned data and instance ids removed; nothing else.
