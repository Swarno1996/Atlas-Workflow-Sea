# Talk to your SQLite database with a LangChain AI Agent

This workflow allows users to interact with a SQLite database using a LangChain AI agent, enabling natural language queries and data retrieval from the database.

**Function:** Revenue operations and data / data and sync  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** Compression, ReadWriteFile  
**AI:** AI nodes, OpenAI  
**Credentials to create:** openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0>"Window Buffer Memory"]:::ai
    n1>"OpenAI Chat Model"]:::ai
    n2(["When clicking Test workflow"]):::trig
    n3["Get chinook.zip example"]:::act
    n4["Extract zip file"]:::act
    n5["Save chinook.db locally"]:::act
    n6["Load local chinook.db"]:::act
    n7["Combine chat input with the binary"]:::act
    n8>"AI Agent"]:::ai
    n9(["Chat Trigger"]):::trig
    n9 --> n6
    n4 --> n5
    n1 -.-> n8
    n0 -.-> n8
    n6 --> n7
    n3 --> n4
    n2 --> n3
    n7 --> n8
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
- E-05 'Get chinook.zip example' has neither retry nor an error path
- E-05 'Get chinook.zip example' has no timeout

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Database_and_Storage/Talk%20to%20your%20SQLite%20database%20with%20a%20LangChain%20AI%20Agent.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
