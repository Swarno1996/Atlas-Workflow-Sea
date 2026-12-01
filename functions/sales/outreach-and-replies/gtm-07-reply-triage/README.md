# GTM-07 Reply triage

Classifies replies to outbound, then stops, snoozes, suppresses or hands off. Auto replies are caught from headers before any model call; low confidence goes to a person.

**Function:** Sales / outreach and replies  
**Tool:** n8n  
**Trigger:** gmailTrigger  
**Apps:** DataTable, Gmail, Slack  
**AI:** AI nodes, OpenAI  
**Credentials to create:** gmailOAuth2, hubspotAppToken, openAiApi, slackApi  
**Checked:** unit and e2e

```mermaid
flowchart LR
    n0(["Watch replies"]):::trig
    n1["Config"]:::act
    n2[["Clean reply"]]:::code
    n3{"Auto reply?"}:::dec
    n4>"Classify reply"]:::ai
    n5>"Model"]:::ai
    n6>"Reply schema"]:::ai
    n7[["Plan actions"]]:::code
    n8[("Update sequence state")]:::store
    n9{"Route action"}:::dec
    n10["Task for owner"]:::act
    n11["Tell the team"]:::act
    n12[("Add to suppression")]:::store
    n13["Ask a person"]:::act
    n5 -.-> n4
    n6 -.-> n4
    n0 --> n1
    n1 --> n2
    n2 --> n3
    n3 -->|yes| n7
    n3 -->|no| n4
    n4 --> n7
    n7 --> n8
    n7 --> n9
    n9 -->|handoff| n10
    n9 -->|suppress| n12
    n9 -->|human_review| n13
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

GTM-Atlas (MIT), built and tested with fixtures and an n8n end to end run. Original: https://github.com/Swarno1996/GTM-Atlas/tree/main/flows/gtm-07-reply-triage

License: MIT. Changes here: credential ids, pinned data and instance ids removed; nothing else.
