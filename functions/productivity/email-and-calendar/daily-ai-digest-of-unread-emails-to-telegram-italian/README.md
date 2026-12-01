# Daily AI digest of unread emails to Telegram (Italian)

Sends a morning Telegram digest of unread Gmail messages, prioritized by urgency with AI. Nodes and setup notes in Italian, ideal for Italian-speaking teams.

**Function:** Personal productivity / email and calendar  
**Tool:** n8n  
**Trigger:** scheduleTrigger  
**Apps:** Gmail, Telegram  
**AI:** AI nodes  
**Credentials to create:** gmailOAuth2  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Ogni mattina alle 8 (lun-ven)"]):::trig
    n1["Prendi email non lette"]:::act
    n2[["Prepara testo per AI"]]:::code
    n3{"Ci sono email?"}:::dec
    n4>"Riassumi con AI"]:::ai
    n5["Invia rassegna su Telegram"]:::act
    n0 --> n1
    n1 --> n2
    n2 --> n3
    n3 -->|yes| n4
    n4 --> n5
    classDef trig fill:#efe5cf,stroke:#2a2018,color:#2a2018
    classDef dec fill:#fff8e8,stroke:#9a2a1c,color:#2a2018
    classDef code fill:#e6efe9,stroke:#2f5d50,color:#1d332c
    classDef store fill:#e9e4f2,stroke:#4b3d78,color:#2a2240
    classDef sub fill:#e3edf5,stroke:#2b4f6e,color:#1c3247
    classDef ai fill:#f6e7e1,stroke:#9a2a1c,color:#3d1a12
    classDef act fill:#ffffff,stroke:#6b5f50,color:#2a2018
```

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Gmail_and_Email_Automation/Daily%20AI%20digest%20of%20unread%20emails%20to%20Telegram%20%28Italian%29.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
