# UTM Link Creator & QR Code Generator

Creates UTM links, generates QR codes, and schedules Google Analytics reports.

**Function:** Marketing / web analytics  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** Airtable, Gmail, GoogleAnalytics  
**AI:** AI nodes, OpenAI  
**Credentials to create:** airtableTokenApi, gmailOAuth2, googleAnalyticsOAuth2, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0>"OpenAI Chat Model1"]:::ai
    n1>"Window Buffer Memory"]:::ai
    n2["Google Analytics"]:::act
    n3(["Create UTM Link & Send To Database"]):::trig
    n4["Set UTM Parameters For Link"]:::act
    n5[["Create UTM Link With Parameters"]]:::code
    n6["Submit UTM Link To Database"]:::act
    n7["Create QR Code With Submitted QR Link"]:::act
    n8(["Schedule Google Analytics Report To Marketing Manager"]):::trig
    n9>"Google Analytics Data Analysis Agent"]:::ai
    n10["Send Summary Report To Marketing Manager"]:::act
    n2 -.-> n9
    n0 -.-> n9
    n1 -.-> n9
    n4 --> n5
    n5 --> n7
    n5 --> n6
    n3 --> n4
    n9 --> n10
    n8 --> n9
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

- E-04 'OpenAI Chat Model1' carries a credential id from another instance; reselect it after import
- E-04 'Google Analytics' carries a credential id from another instance; reselect it after import
- E-04 'Submit UTM Link To Database' carries a credential id from another instance; reselect it after import
- E-05 'Create QR Code With Submitted QR Link' has neither retry nor an error path
- E-05 'Create QR Code With Submitted QR Link' has no timeout
- E-04 'Send Summary Report To Marketing Manager' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Other_Integrations_and_Use_Cases/UTM%20Link%20Creator%20%26%20QR%20Code%20Generator%20with%20Scheduled%20Google%20Analytics%20Reports.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
