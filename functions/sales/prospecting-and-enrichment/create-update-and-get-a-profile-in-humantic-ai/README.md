# Create, update, and get a profile in Humantic AI

Manages user profiles in Humantic AI platform.

**Function:** Sales / prospecting and enrichment  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** HumanticAi  
**AI:** none  
**Credentials to create:** humanticAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["On clicking 'execute'"]):::trig
    n1["Humantic AI"]:::act
    n2["HTTP Request"]:::act
    n3["Humantic AI1"]:::act
    n4["Humantic AI2"]:::act
    n1 --> n2
    n2 --> n3
    n3 --> n4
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

- E-05 'HTTP Request' has neither retry nor an error path
- E-05 'HTTP Request' has no timeout
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Other_Integrations_and_Use_Cases/Create%2C%20update%2C%20and%20get%20a%20profile%20in%20Humantic%20AI.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
