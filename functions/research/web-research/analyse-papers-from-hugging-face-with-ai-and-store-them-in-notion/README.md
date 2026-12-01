# Analyse papers from Hugging Face with AI and store them in Notion

Automatically fetches and analyzes papers from Hugging Face, extracts key information using AI, and stores the structured data in a Notion database.

**Function:** Research and intelligence / web research  
**Tool:** n8n  
**Trigger:** scheduleTrigger  
**Apps:** Notion  
**AI:** AI nodes  
**Credentials to create:** notionApi, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Schedule Trigger"]):::trig
    n1{"If"}:::dec
    n2["Loop Over Items"]:::act
    n3["Split Out"]:::act
    n4["Request Hugging Face Paper"]:::act
    n5["Extract Hugging Face Paper"]:::act
    n6["Check Paper URL Existed"]:::act
    n7["Request Hugging Face Paper Detail"]:::act
    n8>"OpenAI Analysis Abstract"]:::ai
    n9["Store Abstract Notion"]:::act
    n10["Extract Hugging Face Paper Abstract"]:::act
    n1 -->|yes| n7
    n1 -->|no| n2
    n3 --> n2
    n2 --> n6
    n0 --> n4
    n9 --> n2
    n6 --> n1
    n8 --> n9
    n5 --> n3
    n4 --> n5
    n7 --> n10
    n10 --> n8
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

- E-05 'Request Hugging Face Paper' has neither retry nor an error path
- E-05 'Request Hugging Face Paper' has no timeout
- E-04 'Check Paper URL Existed' carries a credential id from another instance; reselect it after import
- E-05 'Request Hugging Face Paper Detail' has neither retry nor an error path
- E-05 'Request Hugging Face Paper Detail' has no timeout
- E-04 'OpenAI Analysis Abstract' carries a credential id from another instance; reselect it after import
- E-04 'Store Abstract Notion' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Notion/Analyse%20papers%20from%20Hugging%20Face%20with%20AI%20and%20store%20them%20in%20Notion.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
