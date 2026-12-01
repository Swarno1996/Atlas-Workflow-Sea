# Hacker News Throwback Machine

Shows what was popular on Hacker News on this day in previous years.

**Function:** Personal productivity / personal and fun  
**Tool:** n8n  
**Trigger:** scheduleTrigger  
**Apps:** Telegram  
**AI:** AI nodes, Google Gemini  
**Credentials to create:** googlePalmApi, telegramApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0>"Basic LLM Chain"]:::ai
    n1>"Google Gemini Chat Model"]:::ai
    n2(["Schedule Trigger"]):::trig
    n3[["CreateYearsList"]]:::code
    n4["CleanUpYearList"]:::act
    n5["SplitOutYearList"]:::act
    n6["GetFrontPage"]:::act
    n7["ExtractDetails"]:::act
    n8["GetHeadlines"]:::act
    n9["GetDate"]:::act
    n10["MergeHeadlinesDate"]:::act
    n11["SingleJson"]:::act
    n12["Telegram"]:::act
    n9 --> n10
    n11 --> n0
    n6 --> n7
    n8 --> n10
    n7 --> n8
    n7 --> n9
    n0 --> n12
    n4 --> n5
    n3 --> n4
    n2 --> n3
    n5 --> n6
    n10 --> n11
    n1 -.-> n0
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

- E-04 'Google Gemini Chat Model' carries a credential id from another instance; reselect it after import
- E-05 'GetFrontPage' has neither retry nor an error path
- E-05 'GetFrontPage' has no timeout
- E-04 'Telegram' carries a credential id from another instance; reselect it after import
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Other_Integrations_and_Use_Cases/Hacker%20News%20Throwback%20Machine%20-%20See%20What%20Was%20Hot%20on%20This%20Day%2C%20Every%20Year%21.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
