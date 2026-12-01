# AI Agent to chat with Supabase_PostgreSQL DB

AI Agent to chat with Supabase_PostgreSQL DB. See the sticky notes in the workflow for setup.

**Function:** Revenue operations and data / data and sync  
**Tool:** n8n  
**Trigger:** chatTrigger  
**Apps:** Postgres  
**AI:** AI nodes, OpenAI  
**Credentials to create:** openAiApi, postgres  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When chat message received"]):::trig
    n1>"OpenAI Chat Model"]:::ai
    n2["DB Schema"]:::act
    n3["Get table definition"]:::act
    n4>"AI Agent"]:::ai
    n5["Run SQL Query"]:::act
    n2 -.-> n4
    n5 -.-> n4
    n1 -.-> n4
    n3 -.-> n4
    n0 --> n4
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
- E-04 'DB Schema' carries a credential id from another instance; reselect it after import
- E-04 'Get table definition' carries a credential id from another instance; reselect it after import
- E-04 'Run SQL Query' carries a credential id from another instance; reselect it after import
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/AI%20Agent%20to%20chat%20with%20Supabase_PostgreSQL%20DB.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
