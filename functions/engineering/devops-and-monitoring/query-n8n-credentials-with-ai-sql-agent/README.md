# Query n8n Credentials with AI SQL Agent

🚨Required You'll need an n8n API key. Note: available workflows will be scoped to your key.

**Function:** Engineering, IT and security / devops and monitoring  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** N8n  
**AI:** AI nodes, OpenAI  
**Credentials to create:** n8nApi, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When clicking Test workflow"]):::trig
    n1["Map Workflows & Credentials"]:::act
    n2[["Save to Database"]]:::code
    n3(["Chat Trigger"]):::trig
    n4>"Query Workflow Credentials Database"]:::ai
    n5>"OpenAI Chat Model"]:::ai
    n6>"Window Buffer Memory"]:::ai
    n7>"Workflow Credentials Helper Agent"]:::ai
    n8["n8n"]:::act
    n8 --> n1
    n3 --> n7
    n5 -.-> n7
    n6 -.-> n7
    n1 --> n2
    n0 --> n8
    n4 -.-> n7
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
- E-04 'n8n' carries a credential id from another instance; reselect it after import
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/Query%20n8n%20Credentials%20with%20AI%20SQL%20Agent.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
