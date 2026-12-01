# GTM-01 Competitor brief

Weekly cited brief on each competitor, with what changed since last week first. Snapshots are kept, so change is measured, not guessed.

**Function:** Research and intelligence / competitor and market  
**Tool:** n8n  
**Trigger:** scheduleTrigger  
**Apps:** DataTable, Gmail  
**AI:** none  
**Credentials to create:** gmailOAuth2, perplexityApi  
**Checked:** unit and e2e

```mermaid
flowchart LR
    n0(["Every Monday 06:50"]):::trig
    n1["Config"]:::act
    n2[("Get competitors")]:::store
    n3["Research competitor"]:::act
    n4[["Parse and compare"]]:::code
    n5[("Save snapshot")]:::store
    n6[["Build brief"]]:::code
    n7["Send brief"]:::act
    n0 --> n1
    n1 --> n2
    n2 --> n3
    n3 --> n4
    n4 --> n5
    n4 --> n6
    n6 --> n7
    classDef trig fill:#efe5cf,stroke:#2a2018,color:#2a2018
    classDef dec fill:#fff8e8,stroke:#9a2a1c,color:#2a2018
    classDef code fill:#e6efe9,stroke:#2f5d50,color:#1d332c
    classDef store fill:#e9e4f2,stroke:#4b3d78,color:#2a2240
    classDef sub fill:#e3edf5,stroke:#2b4f6e,color:#1c3247
    classDef ai fill:#f6e7e1,stroke:#9a2a1c,color:#3d1a12
    classDef act fill:#ffffff,stroke:#6b5f50,color:#2a2018
```

## Credit

GTM-Atlas (MIT), built and tested with fixtures and an n8n end to end run. Original: https://github.com/Swarno1996/GTM-Atlas/tree/main/flows/gtm-01-competitor-brief

License: MIT. Changes here: credential ids, pinned data and instance ids removed; nothing else.
