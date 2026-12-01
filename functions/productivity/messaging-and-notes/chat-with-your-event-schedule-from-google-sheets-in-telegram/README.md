# Chat with your event schedule from Google Sheets in Telegram

Connects a Google Sheet containing an event schedule to Telegram, allowing users to query their schedule through a Telegram bot.

**Function:** Personal productivity / messaging and notes  
**Tool:** n8n  
**Trigger:** telegramTrigger  
**Apps:** Google Sheets, Telegram  
**AI:** AI nodes, LmChatOpenRouter  
**Credentials to create:** googleSheetsOAuth2Api, openRouterApi, telegramApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0["SendTyping"]:::act
    n1["SetResponse"]:::act
    n2["Settings"]:::act
    n3["Schedule"]:::act
    n4[["ScheduleToMarkdown"]]:::code
    n5>"ScheduleBot"]:::ai
    n6["n8nChatSettings"]:::act
    n7["telegramChatSettings"]:::act
    n8(["telegramInput"]):::trig
    n9(["n8nInput"]):::trig
    n10{"Switch"}:::dec
    n11["telegramResponse"]:::act
    n12["n8nResponse"]:::act
    n13>"LLM"]:::ai
    n14>"Memory"]:::ai
    n13 -.-> n5
    n14 -.-> n5
    n10 -->|n8n mode| n12
    n10 -->|telegram mode| n11
    n3 --> n4
    n2 --> n3
    n9 --> n6
    n0 --> n7
    n5 --> n1
    n1 --> n10
    n8 --> n0
    n6 --> n2
    n4 --> n5
    n7 --> n2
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

- E-04 'SendTyping' carries a credential id from another instance; reselect it after import
- E-04 'Schedule' carries a credential id from another instance; reselect it after import
- E-04 'telegramInput' carries a credential id from another instance; reselect it after import
- E-04 'telegramResponse' carries a credential id from another instance; reselect it after import
- E-04 'LLM' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Google_Drive_and_Google_Sheets/Chat%20with%20your%20event%20schedule%20from%20Google%20Sheets%20in%20Telegram.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
