# Generate SEO Seed Keywords Using AI

Generate SEO Seed Keywords Using AI This flow uses an AI node to generate Seed Keywords to focus SEO efforts on based on your ideal customer profile Outputs: - List of 20 Seed Keywords Pre-requisites / Dependencies: - You know your ideal cu

**Function:** Marketing / content and seo  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** core nodes only  
**AI:** AI nodes, Anthropic  
**Credentials to create:** anthropicApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0>"Anthropic Chat Model"]:::ai
    n1["Split Out"]:::act
    n2["Set Ideal Customer Profile (ICP)"]:::act
    n3["Aggregate for AI node"]:::act
    n4>"AI Agent"]:::ai
    n5["Connect to your own database"]:::act
    n6(["When clicking ‘Test workflow’"]):::trig
    n4 --> n1
    n1 --> n5
    n0 -.-> n4
    n3 --> n4
    n2 --> n3
    n6 --> n2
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

- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/AI_Research_RAG_and_Data_Analysis/Generate%20SEO%20Seed%20Keywords%20Using%20AI.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
