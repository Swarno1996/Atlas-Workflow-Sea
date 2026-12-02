# GTM 03: Daily funnel digest

GTM 03: Daily funnel digest

**Function:** Revenue operations and data / reporting and analytics  
**Tool:** n8n  
**Trigger:** scheduleTrigger  
**Apps:** Gmail  
**AI:** none  
**Credentials to create:** gmailOAuth2, httpHeaderAuth  
**Checked:** engine tested, e2e

```mermaid
flowchart LR
    n0(["Daily 09:00"]):::trig
    n1["Config"]:::act
    n2["Get funnel report"]:::act
    n3[["Format digest"]]:::code
    n4["Send digest"]:::act
    n0 --> n1
    n1 --> n2
    n2 --> n3
    n3 --> n4
    classDef trig fill:#efe5cf,stroke:#2a2018,color:#2a2018
    classDef dec fill:#fff8e8,stroke:#9a2a1c,color:#2a2018
    classDef code fill:#e6efe9,stroke:#2f5d50,color:#1d332c
    classDef store fill:#e9e4f2,stroke:#4b3d78,color:#2a2240
    classDef sub fill:#e3edf5,stroke:#2b4f6e,color:#1c3247
    classDef ai fill:#f6e7e1,stroke:#9a2a1c,color:#3d1a12
    classDef act fill:#ffffff,stroke:#6b5f50,color:#2a2018
```

## Before you run it

The GTM-Atlas linter flags these; fix them for production use:

- E-05 'Get funnel report' has neither retry nor an error path

## Credit

gtm-prospecting-engine by Swarnadeep Bhattacharya (MIT); needs the engine server. Original: https://github.com/Swarno1996/gtm-prospecting-engine/blob/main/n8n/03_daily_funnel_digest.json

License: MIT. Changes here: credential ids, pinned data and instance ids removed; nothing else.
