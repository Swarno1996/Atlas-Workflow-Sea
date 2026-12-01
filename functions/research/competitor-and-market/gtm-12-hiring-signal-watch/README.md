# GTM-12 Hiring signal watch

Daily read of public job boards (Greenhouse, Lever, Ashby) for target accounts. New roles that match your buyer personas become signals for GTM-02 scoring.

**Function:** Research and intelligence / competitor and market  
**Tool:** n8n  
**Trigger:** scheduleTrigger  
**Apps:** DataTable, Slack  
**AI:** none  
**Credentials to create:** slackApi  
**Checked:** unit and e2e

```mermaid
flowchart LR
    n0(["Every weekday 06:10"]):::trig
    n1["Config"]:::act
    n2[("Get watched accounts")]:::store
    n3["Read job board"]:::act
    n4[["Flatten and match"]]:::code
    n5["Only new jobs"]:::act
    n6[("Save signal")]:::store
    n7["Summarize"]:::act
    n8["Post signals"]:::act
    n0 --> n1
    n1 --> n2
    n2 --> n3
    n3 --> n4
    n4 --> n5
    n5 --> n6
    n6 --> n7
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

GTM-Atlas (MIT), built and tested with fixtures and an n8n end to end run. Original: https://github.com/Swarno1996/GTM-Atlas/tree/main/flows/gtm-12-hiring-signal-watch

License: MIT. Changes here: credential ids, pinned data and instance ids removed; nothing else.
