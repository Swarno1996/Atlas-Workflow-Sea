# AI Agent to chat with Airtable and analyze data

This workflow creates an AI agent that can chat with Airtable, analyze data, and perform queries based on user requests. It can handle aggregation functions and generate graphs/images.

**Function:** Revenue operations and data / data and sync  
**Tool:** n8n  
**Trigger:** chatTrigger  
**Apps:** Airtable  
**AI:** AI nodes, OpenAI  
**Credentials to create:** airtableTokenApi, httpQueryAuth, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0>"OpenAI Chat Model"]:::ai
    n1>"AI Agent"]:::ai
    n2>"Window Buffer Memory"]:::ai
    n3(["When chat message received"]):::trig
    n4(["Execute Workflow Trigger"]):::trig
    n5["Response"]:::act
    n6{"Switch"}:::dec
    n7["Aggregate"]:::act
    n8["Aggregate1"]:::act
    n9["Merge"]:::act
    n10["Aggregate2"]:::act
    n11{"If1"}:::dec
    n12["Response1"]:::act
    n13>"Search records"]:::ai
    n14>"Process data with code"]:::ai
    n15>"Create map image"]:::ai
    n16>"Get list of bases"]:::ai
    n17>"Get base schema"]:::ai
    n18["Get Bases"]:::act
    n19["Get Base/Tables schema"]:::act
    n20{"If filter description exists"}:::dec
    n21["Airtable - Search records"]:::act
    n22["OpenAI - Generate search filter"]:::act
    n23["Set schema and prompt"]:::act
    n24["Upload file to get link"]:::act
    n25["OpenAI - Download File"]:::act
    n26["OpenAI - Get messages"]:::act
    n27["OpenAI - Run assistant"]:::act
    n28["OpenAI - Send message"]:::act
    n29["OpenAI - Create thread"]:::act
    n11 -->|yes| n5
    n11 -->|no| n25
    n9 --> n21
    n6 -->|get_bases| n18
    n6 -->|get_base_tables_schema| n19
    n6 -->|search| n20
    n6 -->|code| n29
    n7 --> n5
    n18 --> n7
    n8 --> n5
    n10 --> n5
    n13 -.-> n1
    n17 -.-> n1
    n15 -.-> n1
    n16 -.-> n1
    n0 -.-> n1
    n2 -.-> n1
    n26 --> n11
    n28 --> n27
    n23 --> n22
    n19 --> n8
    n29 --> n28
    n25 --> n24
    n27 --> n26
    n14 -.-> n1
    n24 --> n12
    n4 --> n6
    n21 --> n10
    n21 --> n5
    n3 --> n1
    n20 -->|yes| n9
    n20 -->|no| n23
    n22 --> n9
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
- E-04 'Get Bases' carries a credential id from another instance; reselect it after import
- E-04 'Get Base/Tables schema' carries a credential id from another instance; reselect it after import
- E-04 'Airtable - Search records' carries a credential id from another instance; reselect it after import
- E-04 'Airtable - Search records' carries a credential id from another instance; reselect it after import
- E-05 'Airtable - Search records' has no timeout
- E-04 'OpenAI - Generate search filter' carries a credential id from another instance; reselect it after import
- E-05 'OpenAI - Generate search filter' has neither retry nor an error path

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Airtable/AI%20Agent%20to%20chat%20with%20Airtable%20and%20analyze%20data.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
