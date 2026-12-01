# GTM-06 Outbound sequence engine

Sends the next due step for every active contact. State lives in a data table, so replies, unsubscribes and suppressions stop the next send. No execution waits for days.

**Function:** Sales / outreach and replies  
**Tool:** n8n  
**Trigger:** scheduleTrigger  
**Apps:** DataTable, Gmail  
**AI:** none  
**Credentials to create:** gmailOAuth2  
**Checked:** unit and e2e

```mermaid
flowchart LR
    n0(["Hourly on weekdays 8 to 17"]):::trig
    n1["Config"]:::act
    n2[("Get suppression list")]:::store
    n3[("Get due contacts")]:::store
    n4[["Pick sends"]]:::code
    n5{"Action"}:::dec
    n6["Send first email"]:::act
    n7["Reply in thread"]:::act
    n8[["Advance state"]]:::code
    n9[("Save state")]:::store
    n0 --> n1
    n1 --> n2
    n2 --> n3
    n3 --> n4
    n4 --> n5
    n5 -->|send_first| n6
    n5 -->|send_followup| n7
    n5 -->|suppress| n8
    n5 -->|complete| n8
    n6 --> n8
    n8 --> n9
    n7 --> n8
    classDef trig fill:#efe5cf,stroke:#2a2018,color:#2a2018
    classDef dec fill:#fff8e8,stroke:#9a2a1c,color:#2a2018
    classDef code fill:#e6efe9,stroke:#2f5d50,color:#1d332c
    classDef store fill:#e9e4f2,stroke:#4b3d78,color:#2a2240
    classDef sub fill:#e3edf5,stroke:#2b4f6e,color:#1c3247
    classDef ai fill:#f6e7e1,stroke:#9a2a1c,color:#3d1a12
    classDef act fill:#ffffff,stroke:#6b5f50,color:#2a2018
```

## Credit

GTM-Atlas (MIT), built and tested with fixtures and an n8n end to end run. Original: https://github.com/Swarno1996/GTM-Atlas/tree/main/flows/gtm-06-outbound-sequence-engine

License: MIT. Changes here: credential ids, pinned data and instance ids removed; nothing else.
