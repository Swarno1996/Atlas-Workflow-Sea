# Query Perplexity AI from your n8n workflows

Query Perplexity AI from your n8n workflows. See the sticky notes in the workflow for setup.

**Function:** Research and intelligence / web research  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** core nodes only  
**AI:** none  
**Credentials to create:** httpBasicAuth, httpHeaderAuth  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When clicking ‘Test workflow’"]):::trig
    n1["Set Params"]:::act
    n2["Clean Output"]:::act
    n3["Perplexity Request"]:::act
    n1 --> n3
    n3 --> n2
    n0 --> n1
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

- E-04 'Perplexity Request' carries a credential id from another instance; reselect it after import
- E-04 'Perplexity Request' carries a credential id from another instance; reselect it after import
- E-05 'Perplexity Request' has neither retry nor an error path
- E-05 'Perplexity Request' has no timeout
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/AI_Research_RAG_and_Data_Analysis/Query%20Perplexity%20AI%20from%20your%20n8n%20workflows.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
