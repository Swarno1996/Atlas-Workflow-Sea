# Generate SQL queries from schema only - AI-powered

This workflow uses AI to generate SQL queries based on a given database schema, making it easier to interact with databases without manual query writing.

**Function:** Revenue operations and data / data and sync  
**Tool:** n8n  
**Trigger:** chatTrigger  
**Apps:** MySql, ReadWriteFile  
**AI:** AI nodes, OpenAI  
**Credentials to create:** mySql, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0>"OpenAI Chat Model"]:::ai
    n1>"Window Buffer Memory"]:::ai
    n2["No Operation, do nothing"]:::act
    n3["List all tables in a database"]:::act
    n4["Extract database schema"]:::act
    n5["Add table name to output"]:::act
    n6["Convert data to binary"]:::act
    n7["Save file locally"]:::act
    n8["Extract data from file"]:::act
    n9(["Chat Trigger"]):::trig
    n10>"AI Agent"]:::ai
    n11(["When clicking Test workflow"]):::trig
    n12["Combine schema data and chat input"]:::act
    n13["Load the schema from the local file"]:::act
    n14["Extract SQL query"]:::act
    n15{"Check if query exists"}:::dec
    n16["Format query results"]:::act
    n17["Run SQL query"]:::act
    n18["Prepare final output"]:::act
    n19["Combine query result and chat answer"]:::act
    n10 --> n14
    n9 --> n13
    n17 --> n16
    n14 --> n15
    n0 -.-> n10
    n16 --> n19
    n1 -.-> n10
    n15 -->|yes| n17
    n15 -->|yes| n19
    n15 -->|no| n2
    n6 --> n7
    n8 --> n12
    n4 --> n5
    n5 --> n6
    n3 --> n4
    n11 --> n3
    n12 --> n10
    n13 --> n8
    n19 --> n18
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
- E-04 'List all tables in a database' carries a credential id from another instance; reselect it after import
- E-04 'Extract database schema' carries a credential id from another instance; reselect it after import
- E-04 'Run SQL query' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Database_and_Storage/Generate%20SQL%20queries%20from%20schema%20only%20-%20AI-powered.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
