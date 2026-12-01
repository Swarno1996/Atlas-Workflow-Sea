# Receive and Send Messages Across WhatsApp, Instagram and Facebook Messenger with Fiwano

Receive → Any Logic → Send WhatsApp · Instagram DM · Facebook Messenger One Trigger/Action node set for three channels.

**Function:** Customer success and support / support  
**Tool:** n8n  
**Trigger:** fiwanoTrigger  
**Apps:** Fiwano  
**AI:** none  
**Credentials to create:** none  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Fiwano Trigger"]):::trig
    n1{"Example — route by message type"}:::dec
    n2["Example — send text reply"]:::act
    n3["Example — send attachment reply"]:::act
    n0 --> n1
    n1 -->|yes| n2
    n1 -->|no| n3
    classDef trig fill:#efe5cf,stroke:#2a2018,color:#2a2018
    classDef dec fill:#fff8e8,stroke:#9a2a1c,color:#2a2018
    classDef code fill:#e6efe9,stroke:#2f5d50,color:#1d332c
    classDef store fill:#e9e4f2,stroke:#4b3d78,color:#2a2240
    classDef sub fill:#e3edf5,stroke:#2b4f6e,color:#1c3247
    classDef ai fill:#f6e7e1,stroke:#9a2a1c,color:#3d1a12
    classDef act fill:#ffffff,stroke:#6b5f50,color:#2a2018
```

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/WhatsApp/Receive%20and%20Send%20Messages%20Across%20WhatsApp%2C%20Instagram%20and%20Facebook%20Messenger%20with%20Fiwano.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
