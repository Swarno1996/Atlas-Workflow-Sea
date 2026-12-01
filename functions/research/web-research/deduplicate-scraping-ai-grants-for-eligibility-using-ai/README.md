# Deduplicate Scraping AI Grants for Eligibility using AI

Deduplicate Scraping AI Grants for Eligibility using AI. See the sticky notes in the workflow for setup.

**Function:** Research and intelligence / web research  
**Tool:** n8n  
**Trigger:** scheduleTrigger  
**Apps:** Airtable, Gmail  
**AI:** AI nodes, OpenAI  
**Credentials to create:** airtableTokenApi, gmailOAuth2, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0["Grants to List"]:::act
    n1["Get Grant Details"]:::act
    n2>"OpenAI Chat Model"]:::ai
    n3>"Summarize Synopsis"]:::ai
    n4>"Eligibility Factors"]:::ai
    n5>"OpenAI Chat Model1"]:::ai
    n6["Merge"]:::act
    n7["Save to Tracker"]:::act
    n8["Only New Grants"]:::act
    n9["AI Grants since Yesterday"]:::act
    n10["Get New Eligible Grants Today"]:::act
    n11["Generate Email"]:::act
    n12(["Everyday @ 9am"]):::trig
    n13(["Everyday @ 8.30am"]):::trig
    n14["Get Subscribers"]:::act
    n15["Send Subscriber Email"]:::act
    n6 --> n7
    n12 --> n10
    n11 --> n14
    n0 --> n8
    n14 --> n15
    n8 --> n1
    n13 --> n9
    n1 --> n3
    n1 --> n4
    n2 -.-> n3
    n5 -.-> n4
    n3 --> n6
    n4 --> n6
    n9 --> n0
    n10 --> n11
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

- E-05 'Get Grant Details' has neither retry nor an error path
- E-05 'Get Grant Details' has no timeout
- E-04 'OpenAI Chat Model' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat Model1' carries a credential id from another instance; reselect it after import
- E-04 'Save to Tracker' carries a credential id from another instance; reselect it after import
- E-05 'AI Grants since Yesterday' has neither retry nor an error path
- E-05 'AI Grants since Yesterday' has no timeout
- E-04 'Get New Eligible Grants Today' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/AI_Research_RAG_and_Data_Analysis/Deduplicate%20Scraping%20AI%20Grants%20for%20Eligibility%20using%20AI.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
