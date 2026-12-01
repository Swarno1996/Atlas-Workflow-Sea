# Automated AI image analysis and response via Telegram

Lets users send images to Telegram and receive AI-based analysis and feedback automatically.

**Function:** AI building blocks / vision and media  
**Tool:** n8n  
**Trigger:** telegramTrigger  
**Apps:** Telegram  
**AI:** AI nodes  
**Credentials to create:** openAiApi, telegramApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Get the Image"]):::trig
    n1["Send Content for the Analyzed image"]:::act
    n2["Update Telegram Error Message"]:::act
    n3["Wait"]:::act
    n4>"Analyze image"]:::ai
    n5{"Switch ( image or not )"}:::dec
    n3 --> n2
    n4 --> n1
    n0 --> n5
    n5 -->|Image| n4
    n5 -->|Empty| n3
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

- E-04 'Get the Image' carries a credential id from another instance; reselect it after import
- E-04 'Send Content for the Analyzed image' carries a credential id from another instance; reselect it after import
- E-04 'Update Telegram Error Message' carries a credential id from another instance; reselect it after import
- E-04 'Analyze image' carries a credential id from another instance; reselect it after import
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Telegram/Automated%20AI%20image%20analysis%20and%20response%20via%20Telegram.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
