# Google Analytics: Weekly Report

Welcome to my Google Analytics Weekly Report Workflow!

**Function:** Marketing / web analytics  
**Tool:** n8n  
**Trigger:** scheduleTrigger  
**Apps:** EmailSend, GoogleAnalytics, Telegram  
**AI:** AI nodes  
**Credentials to create:** googleAnalyticsOAuth2, openAiApi, smtp, telegramApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Schedule Trigger"]):::trig
    n1["Google Analytics Letzte 7 Tage"]:::act
    n2["Send Email"]:::act
    n3["Telegram"]:::act
    n4>"Processing for Telegram"]:::ai
    n5>"Calculator"]:::ai
    n6["Google Analytics: Past 7 days of the previous year"]:::act
    n7["Summarize Data"]:::act
    n8["Summarize Data1"]:::act
    n9[["Calculation same period previous year"]]:::code
    n10["Assign data"]:::act
    n11["Assign data1"]:::act
    n12>"Processing for email"]:::ai
    n5 -.-> n12
    n10 --> n7
    n11 --> n8
    n7 --> n9
    n8 --> n12
    n0 --> n1
    n12 --> n2
    n12 --> n4
    n4 --> n3
    n1 --> n10
    n9 --> n6
    n6 --> n11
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

- E-04 'Google Analytics Letzte 7 Tage' carries a credential id from another instance; reselect it after import
- E-04 'Send Email' carries a credential id from another instance; reselect it after import
- E-04 'Telegram' carries a credential id from another instance; reselect it after import
- E-04 'Processing for Telegram' carries a credential id from another instance; reselect it after import
- E-04 'Google Analytics: Past 7 days of the previous year' carries a credential id from another instance; reselect it after import
- E-04 'Processing for email' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/AI_Research_RAG_and_Data_Analysis/Create%20a%20Google%20Analytics%20Data%20Report%20with%20AI%20and%20sent%20it%20to%20E-Mail%20and%20Telegram.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
