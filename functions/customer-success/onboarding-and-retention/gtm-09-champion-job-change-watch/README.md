# GTM-09 Champion job change watch

Weekly check of every champion's current employer. A move opens a door at the new company and flags a risk at the old account; both go to the owner.

**Function:** Customer success and support / onboarding and retention  
**Tool:** n8n  
**Trigger:** scheduleTrigger  
**Apps:** DataTable, Slack  
**AI:** none  
**Credentials to create:** httpHeaderAuth, hubspotAppToken, slackApi  
**Checked:** unit and e2e

```mermaid
flowchart LR
    n0(["Every Tuesday 06:30"]):::trig
    n1["Config"]:::act
    n2[("Get champions")]:::store
    n3["Look up person"]:::act
    n4[["Detect change"]]:::code
    n5[("Save check")]:::store
    n6{"Moved?"}:::dec
    n7["Find new company"]:::act
    n8[["Build alert"]]:::code
    n9["Task for owner"]:::act
    n10["Tell the owner channel"]:::act
    n11[("Record new employer")]:::store
    n0 --> n1
    n1 --> n2
    n2 --> n3
    n3 --> n4
    n4 --> n6
    n4 --> n5
    n6 -->|yes| n7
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

GTM-Atlas (MIT), built and tested with fixtures and an n8n end to end run. Original: https://github.com/Swarno1996/GTM-Atlas/tree/main/flows/gtm-09-champion-job-change-watch

License: MIT. Changes here: credential ids, pinned data and instance ids removed; nothing else.
