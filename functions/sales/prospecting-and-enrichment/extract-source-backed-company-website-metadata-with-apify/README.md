# Extract source-backed company website metadata with Apify

Validates one company domain, runs a cost-capped Apify Actor, and accepts exactly one website-metadata candidate result with provenance for human CRM review.

**Function:** Sales / prospecting and enrichment  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** core nodes only  
**AI:** none  
**Credentials to create:** httpHeaderAuth  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Run manually"]):::trig
    n1["Set company domain"]:::act
    n2[["Validate domain"]]:::code
    n3["Extract metadata on Apify"]:::act
    n4[["Validate metadata result"]]:::code
    n0 --> n1
    n1 --> n2
    n2 --> n3
    n3 --> n4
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

- E-05 'Extract metadata on Apify' has neither retry nor an error path

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Other_Integrations_and_Use_Cases/Extract%20source-backed%20company%20website%20metadata%20with%20Apify.json (also published as 1 near copies)

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
