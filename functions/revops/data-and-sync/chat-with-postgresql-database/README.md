# Chat with Postgresql Database

This workflow enables an AI assistant to chat with a PostgreSQL database, allowing users to query and retrieve data using natural language. It supports custom SQL queries and schema introspection.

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
    n1>"AI Agent"]:::ai
    n2>"OpenAI Chat Model"]:::ai
    n3["Get Table Definition"]:::act
    n4>"Chat History"]:::ai
    n5["Execute SQL Query"]:::act
    n6["Get DB Schema and Tables List"]:::act
    n4 -.-> n1
    n5 -.-> n1
    n2 -.-> n1
    n3 -.-> n1
    n0 --> n1
    n6 -.-> n1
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
- E-04 'Get Table Definition' carries a credential id from another instance; reselect it after import
- E-04 'Execute SQL Query' carries a credential id from another instance; reselect it after import
- E-04 'Get DB Schema and Tables List' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Database_and_Storage/Chat%20with%20Postgresql%20Database.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
