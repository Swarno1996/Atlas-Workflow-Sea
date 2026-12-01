# GTM-05 Inbound speed to lead

Website and form leads: guard the payload, answer the caller at once, dedupe, write the CRM through GTM-04, tier, and put a task with an SLA in front of the owner.

**Function:** Sales / inbound and qualification  
**Tool:** n8n  
**Trigger:** webhook  
**Apps:** DataTable, Slack  
**AI:** none  
**Credentials to create:** hubspotAppToken, slackApi  
**Checked:** unit and e2e

```mermaid
flowchart LR
    n0(["Lead webhook"]):::trig
    n1[["Normalize and guard"]]:::code
    n2{"Payload valid?"}:::dec
    n3["Reply 202 accepted"]:::act
    n4["Reply 400"]:::act
    n5["Once per lead per day"]:::act
    n6["Config"]:::act
    n7["Shape for CRM guard"]:::act
    n8[/"CRM guard"/]:::sub
    n9[["Tier and owner"]]:::code
    n10{"Route by tier"}:::dec
    n11["Task with SLA"]:::act
    n12["Alert owner channel"]:::act
    n13[("Enroll in nurture")]:::store
    n0 --> n1
    n1 --> n2
    n2 -->|yes| n3
    n2 -->|no| n4
    n3 --> n5
    n5 --> n6
    n6 --> n7
    n7 --> n8
    n8 --> n9
    n9 --> n10
    n10 -->|hot| n11
    n10 -->|warm| n11
    n10 -->|cold| n13
    n11 --> n12
    classDef trig fill:#efe5cf,stroke:#2a2018,color:#2a2018
    classDef dec fill:#fff8e8,stroke:#9a2a1c,color:#2a2018
    classDef code fill:#e6efe9,stroke:#2f5d50,color:#1d332c
    classDef store fill:#e9e4f2,stroke:#4b3d78,color:#2a2240
    classDef sub fill:#e3edf5,stroke:#2b4f6e,color:#1c3247
    classDef ai fill:#f6e7e1,stroke:#9a2a1c,color:#3d1a12
    classDef act fill:#ffffff,stroke:#6b5f50,color:#2a2018
```

## Credit

GTM-Atlas (MIT), built and tested with fixtures and an n8n end to end run. Original: https://github.com/Swarno1996/GTM-Atlas/tree/main/flows/gtm-05-inbound-speed-to-lead

License: MIT. Changes here: credential ids, pinned data and instance ids removed; nothing else.
