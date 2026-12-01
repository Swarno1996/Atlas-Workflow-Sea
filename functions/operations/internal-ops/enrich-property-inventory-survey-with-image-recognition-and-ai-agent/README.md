# Enrich Property Inventory Survey with Image Recognition and AI Agent

Enrich Property Inventory Survey with Image Recognition and AI Agent. See the sticky notes in the workflow for setup.

**Function:** Operations, HR and finance / internal ops  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** Airtable  
**AI:** AI nodes, OpenAI  
**Credentials to create:** airtableTokenApi, httpHeaderAuth, openAiApi, serpApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When clicking Test workflow"]):::trig
    n1>"OpenAI Chat Model1"]:::ai
    n2["Get Applicable Rows"]:::act
    n3(["Execute Workflow Trigger"]):::trig
    n4["Edit Fields"]:::act
    n5["Fallback Response"]:::act
    n6["SERP Google Reverse Image API"]:::act
    n7["Reverse Image Search Response"]:::act
    n8>"Reverse Image Search Tool"]:::ai
    n9["Firecrawl Scrape API"]:::act
    n10{"Scrape Success?"}:::dec
    n11["Firecrawl Scrape Success Response"]:::act
    n12["Firecrawl scrape Error Response"]:::act
    n13>"Firecrawl Web Scaper Tool"]:::ai
    n14>"Structured Output Parser"]:::ai
    n15["Enrich Product Rows"]:::act
    n16>"Analyse Image"]:::ai
    n17>"Object Identifier Agent"]:::ai
    n18{"Actions Router"}:::dec
    n4 --> n18
    n16 --> n17
    n18 -->|serp.google_reverse_image| n6
    n18 -->|firecrawl.scrape| n9
    n18 -->|other| n5
    n10 -->|yes| n11
    n10 -->|no| n12
    n1 -.-> n17
    n2 --> n16
    n9 --> n10
    n17 --> n15
    n3 --> n4
    n14 -.-> n17
    n13 -.-> n17
    n8 -.-> n17
    n6 --> n7
    n0 --> n2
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
- E-04 'Get Applicable Rows' carries a credential id from another instance; reselect it after import
- E-04 'SERP Google Reverse Image API' carries a credential id from another instance; reselect it after import
- E-05 'SERP Google Reverse Image API' has neither retry nor an error path
- E-05 'SERP Google Reverse Image API' has no timeout
- E-04 'Firecrawl Scrape API' carries a credential id from another instance; reselect it after import
- E-05 'Firecrawl Scrape API' has neither retry nor an error path
- E-05 'Firecrawl Scrape API' has no timeout

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/AI_Research_RAG_and_Data_Analysis/Enrich%20Property%20Inventory%20Survey%20with%20Image%20Recognition%20and%20AI%20Agent.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
