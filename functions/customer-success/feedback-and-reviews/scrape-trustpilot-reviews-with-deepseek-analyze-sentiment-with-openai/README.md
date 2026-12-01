# Scrape Trustpilot Reviews with DeepSeek, Analyze Sentiment with OpenAI

Scrape Trustpilot Reviews with DeepSeek, Analyze Sentiment with OpenAI. See the sticky notes in the workflow for setup.

**Function:** Customer success and support / feedback and reviews  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** Google Sheets  
**AI:** AI nodes, OpenAI  
**Credentials to create:** googleSheetsOAuth2Api, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0["Split Out"]:::act
    n1>"Information Extractor"]:::ai
    n2{"If"}:::dec
    n3(["When clicking ‘Test workflow’"]):::trig
    n4["Limit1"]:::act
    n5["Set Parameters"]:::act
    n6["Get reviews"]:::act
    n7["Extract"]:::act
    n8["Get rows"]:::act
    n9["Get Google Sheets"]:::act
    n10["Get Single review"]:::act
    n11["Extract review"]:::act
    n12["Update sheet"]:::act
    n13>"Sentiment Analysis"]:::ai
    n14>"DeepSeek Chat Model"]:::ai
    n15>"OpenAI Chat Model"]:::ai
    n2 -->|yes| n10
    n4 --> n9
    n7 --> n0
    n8 --> n2
    n0 --> n4
    n6 --> n7
    n11 --> n1
    n5 --> n6
    n9 --> n8
    n10 --> n11
    n15 -.-> n13
    n13 --> n12
    n13 --> n12
    n13 --> n12
    n14 -.-> n1
    n1 --> n13
    n3 --> n5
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

- E-05 'Get reviews' has neither retry nor an error path
- E-05 'Get reviews' has no timeout
- E-04 'Get rows' carries a credential id from another instance; reselect it after import
- E-04 'Get Google Sheets' carries a credential id from another instance; reselect it after import
- E-05 'Get Single review' has neither retry nor an error path
- E-05 'Get Single review' has no timeout
- E-04 'Update sheet' carries a credential id from another instance; reselect it after import
- E-04 'DeepSeek Chat Model' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/AI_Research_RAG_and_Data_Analysis/Scrape%20Trustpilot%20Reviews%20with%20DeepSeek%2C%20Analyze%20Sentiment%20with%20OpenAI.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
