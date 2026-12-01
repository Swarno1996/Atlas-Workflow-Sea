# GTM-00 Error alerts

Every GTM flow points its error workflow here. One readable Slack alert per failed execution.

**Function:** Revenue operations and data / reliability  
**Tool:** n8n  
**Trigger:** errorTrigger  
**Apps:** Slack  
**AI:** none  
**Credentials to create:** slackApi  
**Checked:** unit and e2e

```mermaid
flowchart LR
    n0(["On workflow error"]):::trig
    n1["Config"]:::act
    n2[["Format alert"]]:::code
    n3["Alert the channel"]:::act
    n0 --> n1
    n1 --> n2
    n2 --> n3
    classDef trig fill:#efe5cf,stroke:#2a2018,color:#2a2018
    classDef dec fill:#fff8e8,stroke:#9a2a1c,color:#2a2018
    classDef code fill:#e6efe9,stroke:#2f5d50,color:#1d332c
    classDef store fill:#e9e4f2,stroke:#4b3d78,color:#2a2240
    classDef sub fill:#e3edf5,stroke:#2b4f6e,color:#1c3247
    classDef ai fill:#f6e7e1,stroke:#9a2a1c,color:#3d1a12
    classDef act fill:#ffffff,stroke:#6b5f50,color:#2a2018
```

## Credit

GTM-Atlas (MIT), built and tested with fixtures and an n8n end to end run. Original: https://github.com/Swarno1996/GTM-Atlas/tree/main/flows/gtm-00-error-alerts

License: MIT. Changes here: credential ids, pinned data and instance ids removed; nothing else.
