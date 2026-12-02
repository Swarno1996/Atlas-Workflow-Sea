# GTM 04: Error alerts

GTM 04: Error alerts

**Function:** Revenue operations and data / reliability  
**Tool:** n8n  
**Trigger:** errorTrigger  
**Apps:** Gmail  
**AI:** none  
**Credentials to create:** gmailOAuth2  
**Checked:** engine tested, import

```mermaid
flowchart LR
    n0(["On workflow error"]):::trig
    n1["Send error alert"]:::act
    n0 --> n1
    classDef trig fill:#efe5cf,stroke:#2a2018,color:#2a2018
    classDef dec fill:#fff8e8,stroke:#9a2a1c,color:#2a2018
    classDef code fill:#e6efe9,stroke:#2f5d50,color:#1d332c
    classDef store fill:#e9e4f2,stroke:#4b3d78,color:#2a2240
    classDef sub fill:#e3edf5,stroke:#2b4f6e,color:#1c3247
    classDef ai fill:#f6e7e1,stroke:#9a2a1c,color:#3d1a12
    classDef act fill:#ffffff,stroke:#6b5f50,color:#2a2018
```

## Credit

gtm-prospecting-engine by Swarnadeep Bhattacharya (MIT); needs the engine server. Original: https://github.com/Swarno1996/gtm-prospecting-engine/blob/main/n8n/04_error_alerts.json

License: MIT. Changes here: credential ids, pinned data and instance ids removed; nothing else.
