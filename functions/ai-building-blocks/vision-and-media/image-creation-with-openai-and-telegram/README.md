# Image Creation with OpenAI and Telegram

Image Creation with OpenAI and Telegram. See the sticky notes in the workflow for setup.

**Function:** AI building blocks / vision and media  
**Tool:** n8n  
**Trigger:** telegramTrigger  
**Apps:** Telegram  
**AI:** AI nodes  
**Credentials to create:** openAiApi, telegramApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Telegram Trigger"]):::trig
    n1>"OpenAI"]:::ai
    n2["Telegram"]:::act
    n3["Merge"]:::act
    n4["Aggregate"]:::act
    n3 --> n4
    n1 --> n3
    n4 --> n2
    n0 --> n1
    n0 --> n3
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

- E-04 'Telegram Trigger' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI' carries a credential id from another instance; reselect it after import
- E-04 'Telegram' carries a credential id from another instance; reselect it after import
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Telegram/Image%20Creation%20with%20OpenAI%20and%20Telegram.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
