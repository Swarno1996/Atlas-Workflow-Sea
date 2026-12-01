# HN Who is Hiring Scrape

HN Who is Hiring Scrape. See the sticky notes in the workflow for setup.

**Function:** Research and intelligence / competitor and market  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** Airtable  
**AI:** AI nodes, OpenAI  
**Credentials to create:** airtableTokenApi, httpHeaderAuth, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When clicking ‘Test workflow’"]):::trig
    n1["Split Out"]:::act
    n2>"OpenAI Chat Model"]:::ai
    n3>"Structured Output Parser"]:::ai
    n4["Search for Who is hiring posts"]:::act
    n5["Get relevant data"]:::act
    n6["Get latest post"]:::act
    n7["Split out children (jobs)"]:::act
    n8>"Trun into structured data"]:::ai
    n9["Extract text"]:::act
    n10[["Clean text"]]:::code
    n11["Limit for testing (optional)"]:::act
    n12["Write results to airtable"]:::act
    n13["HI API: Get the individual job post"]:::act
    n14["HN API: Get Main Post"]:::act
    n1 --> n5
    n10 --> n11
    n9 --> n10
    n6 --> n14
    n5 --> n6
    n2 -.-> n8
    n14 --> n7
    n3 -.-> n8
    n7 --> n13
    n8 --> n12
    n11 --> n8
    n4 --> n1
    n0 --> n4
    n13 --> n9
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

- E-04 'OpenAI Chat Model' carries a credential id from another instance; reselect it after import
- E-04 'Search for Who is hiring posts' carries a credential id from another instance; reselect it after import
- E-05 'Search for Who is hiring posts' has neither retry nor an error path
- E-05 'Search for Who is hiring posts' has no timeout
- E-04 'Write results to airtable' carries a credential id from another instance; reselect it after import
- E-05 'HI API: Get the individual job post' has neither retry nor an error path
- E-05 'HI API: Get the individual job post' has no timeout
- E-05 'HN API: Get Main Post' has neither retry nor an error path

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/AI_Research_RAG_and_Data_Analysis/Hacker%20News%20Job%20Listing%20Scraper%20and%20Parser.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
