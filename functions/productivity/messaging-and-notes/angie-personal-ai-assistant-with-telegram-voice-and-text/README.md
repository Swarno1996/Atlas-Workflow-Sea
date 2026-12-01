# Angie, Personal AI Assistant with Telegram Voice and Text

Personal voice & text assistant bot that answers queries, manages tasks, and interacts naturally using AI.

**Function:** Personal productivity / messaging and notes  
**Tool:** n8n  
**Trigger:** telegramTrigger  
**Apps:** Baserow, Gmail, Google Calendar, Telegram  
**AI:** AI nodes, OpenAI  
**Credentials to create:** baserowApi, gmailOAuth2, googleCalendarOAuth2Api, openAiApi, telegramApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0["Google Calendar"]:::act
    n1>"Window Buffer Memory"]:::ai
    n2["Get Email"]:::act
    n3>"OpenAI Chat Model"]:::ai
    n4(["Listen for incoming events"]):::trig
    n5["Telegram"]:::act
    n6{"If"}:::dec
    n7>"Speech to Text"]:::ai
    n8["Voice or Text"]:::act
    n9["Get Voice File"]:::act
    n10>"Angie, AI Assistant 👩🏻‍🏫"]:::ai
    n11["Tasks"]:::act
    n12["Contacts"]:::act
    n6 -->|yes| n9
    n6 -->|no| n10
    n11 -.-> n10
    n12 -.-> n10
    n2 -.-> n10
    n8 --> n6
    n9 --> n7
    n7 --> n10
    n0 -.-> n10
    n3 -.-> n10
    n1 -.-> n10
    n4 --> n8
    n10 --> n5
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

- E-04 'Google Calendar' carries a credential id from another instance; reselect it after import
- E-04 'Get Email' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat Model' carries a credential id from another instance; reselect it after import
- E-04 'Listen for incoming events' carries a credential id from another instance; reselect it after import
- E-04 'Telegram' carries a credential id from another instance; reselect it after import
- E-04 'Speech to Text' carries a credential id from another instance; reselect it after import
- E-04 'Get Voice File' carries a credential id from another instance; reselect it after import
- E-04 'Tasks' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Telegram/Angie%2C%20Personal%20AI%20Assistant%20with%20Telegram%20Voice%20and%20Text.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
