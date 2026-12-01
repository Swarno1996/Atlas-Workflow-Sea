# Notion AI Assistant Generator

Generates a custom AI Assistant chatbot workflow for a specific Notion database schema, allowing users to chat with their Notion data.

**Function:** AI building blocks / agents and chatbots  
**Tool:** n8n  
**Trigger:** chatTrigger  
**Apps:** Notion  
**AI:** AI nodes, Anthropic  
**Credentials to create:** anthropicApi, notionApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0["Notion"]:::act
    n1["Return success to chat"]:::act
    n2>"Auto-fixing Output Parser"]:::ai
    n3>"Anthropic Chat Model"]:::ai
    n4["Set schema for eval"]:::act
    n5["Return error to chat"]:::act
    n6>"Anthropic Chat Model1"]:::ai
    n7["standardize schema"]:::act
    n8[["Simplify properties object"]]:::code
    n9>"Structured Output Parser"]:::ai
    n10[["Set input data"]]:::code
    n11["Set schem for rerun"]:::act
    n12["Add feedback prompt"]:::act
    n13{"Check for WF JSON errors"}:::dec
    n14>"Generate Workflow Agent"]:::ai
    n15>"Anthropic Chat Model2"]:::ai
    n16(["When chat message received"]):::trig
    n17>"Valid n8n workflow JSON?"]:::ai
    n0 --> n7
    n0 --> n5
    n10 --> n14
    n7 --> n8
    n12 --> n11
    n11 --> n10
    n4 --> n13
    n3 -.-> n14
    n6 -.-> n2
    n15 -.-> n17
    n14 --> n4
    n13 -->|Placeholder jsonBody in tool| n12
    n13 -->|other| n17
    n9 -.-> n2
    n17 --> n11
    n17 --> n1
    n2 -.-> n14
    n8 --> n10
    n16 --> n0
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

- E-04 'Notion' carries a credential id from another instance; reselect it after import
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Notion/Notion%20AI%20Assistant%20Generator.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
