# DataForge Lite - AI URL Data Extractor

POST any URL and extract structured data using OpenAI. Returns clean JSON output for easy integration with other workflows.

**Function:** Research and intelligence / web research  
**Tool:** n8n  
**Trigger:** webhook  
**Apps:** OpenAI  
**AI:** none  
**Credentials to create:** none  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Scrape URL"]):::trig
    n1[["Validate"]]:::code
    n2["Fetch Page"]:::act
    n3[["Extract Text"]]:::code
    n4["AI: Extract Data"]:::act
    n5["Respond"]:::act
    n0 --> n1
    n1 --> n2
    n2 --> n3
    n3 --> n4
    n4 --> n5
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

- E-06 webhook 'Scrape URL' has no authentication; add header auth or verify a signature in code

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/AI_Research_RAG_and_Data_Analysis/DataForge%20Lite%20-%20AI%20URL%20Data%20Extractor.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
