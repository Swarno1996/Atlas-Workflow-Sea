# AI Customer feedback sentiment analysis

Sentiment analysis on customer feedback.

**Function:** Customer success and support / feedback and reviews  
**Tool:** n8n  
**Trigger:** formTrigger  
**Apps:** Google Sheets, OpenAI  
**AI:** none  
**Credentials to create:** googleSheetsOAuth2Api, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0["Add customer feedback to Google Sheets"]:::act
    n1["Merge sentiment with form content"]:::act
    n2["Classify feedback with OpenAI"]:::act
    n3(["Submit form with customer feedback"]):::trig
    n2 --> n1
    n1 --> n0
    n3 --> n2
    n3 --> n1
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

- E-04 'Add customer feedback to Google Sheets' carries a credential id from another instance; reselect it after import
- E-04 'Classify feedback with OpenAI' carries a credential id from another instance; reselect it after import
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/AI%20Customer%20feedback%20sentiment%20analysis.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
