# AI Powered Web Scraping with Jina, Google Sheets and OpenAI _ the EASY way

Start here: Step-by Step Youtube Tutorial :star: !AI Powered Web Scraping : the EASY way with n8n and Jina.ai (no-code!) Google Sheet Example

**Function:** Research and intelligence / web research  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** Google Sheets  
**AI:** AI nodes, OpenAI  
**Credentials to create:** googleSheetsOAuth2Api, httpHeaderAuth, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When clicking Test workflow"]):::trig
    n1["Split Out"]:::act
    n2["Save to Google Sheets"]:::act
    n3>"OpenAI Chat Model"]:::ai
    n4>"Information Extractor"]:::ai
    n5["Jina Fetch"]:::act
    n1 --> n2
    n5 --> n4
    n3 -.-> n4
    n4 --> n1
    n0 --> n5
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

- E-04 'Save to Google Sheets' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat Model' carries a credential id from another instance; reselect it after import
- E-04 'Jina Fetch' carries a credential id from another instance; reselect it after import
- E-05 'Jina Fetch' has neither retry nor an error path
- E-05 'Jina Fetch' has no timeout
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/AI%20Powered%20Web%20Scraping%20with%20Jina%2C%20Google%20Sheets%20and%20OpenAI%20_%20the%20EASY%20way.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
