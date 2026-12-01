# Convert URL HTML to Markdown Format and Get Page Links

This workflow converts HTML content from a given URL into Markdown format and extracts all page links, useful for content scraping and analysis.

**Function:** Research and intelligence / web research  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** core nodes only  
**AI:** none  
**Credentials to create:** httpHeaderAuth  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When clicking ‘Test workflow’"]):::trig
    n1["Wait"]:::act
    n2["Connect to your own data source"]:::act
    n3["Get urls from own data source"]:::act
    n4["Example fields from data source"]:::act
    n5["40 items at a time"]:::act
    n6["10 at a time"]:::act
    n7["Markdown data and Links"]:::act
    n8["Split out page URLs"]:::act
    n9["Retrieve Page Markdown and Links"]:::act
    n1 --> n6
    n6 --> n9
    n5 --> n6
    n8 --> n5
    n7 --> n2
    n3 --> n4
    n2 --> n1
    n4 --> n8
    n9 --> n7
    n0 --> n3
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

- E-04 'Retrieve Page Markdown and Links' carries a credential id from another instance; reselect it after import
- E-05 'Retrieve Page Markdown and Links' has no timeout
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/PDF_and_Document_Processing/Convert%20URL%20HTML%20to%20Markdown%20Format%20and%20Get%20Page%20Links.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
