# Notion knowledge base AI assistant

Creates an AI assistant that can search and retrieve information from a Notion knowledge base, providing answers to user queries.

**Function:** AI building blocks / rag and knowledge  
**Tool:** n8n  
**Trigger:** chatTrigger  
**Apps:** Notion  
**AI:** AI nodes, OpenAI  
**Credentials to create:** notionApi, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0>"OpenAI Chat Model"]:::ai
    n1>"Search notion database"]:::ai
    n2["Get database details"]:::act
    n3>"Window Buffer Memory"]:::ai
    n4>"Search inside database record"]:::ai
    n5["Format schema"]:::act
    n6>"AI Agent"]:::ai
    n7(["When chat message received"]):::trig
    n5 --> n6
    n0 -.-> n6
    n2 --> n5
    n3 -.-> n6
    n1 -.-> n6
    n7 --> n2
    n4 -.-> n6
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
- E-04 'Search notion database' carries a credential id from another instance; reselect it after import
- E-04 'Get database details' carries a credential id from another instance; reselect it after import
- E-04 'Search inside database record' carries a credential id from another instance; reselect it after import
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Notion/Notion%20knowledge%20base%20AI%20assistant.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
