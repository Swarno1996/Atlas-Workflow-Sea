# Visualize SQL Agent queries with OpenAI and Quickchart.io

Creates visualizations from SQL queries using OpenAI and Quickchart.io.

**Function:** Revenue operations and data / reporting and analytics  
**Tool:** n8n  
**Trigger:** executeWorkflowTrigger  
**Apps:** core nodes only  
**AI:** AI nodes, OpenAI  
**Credentials to create:** openAiApi, postgres  
**Checked:** lint and import

```mermaid
flowchart LR
    n0>"OpenAI Chat Model"]:::ai
    n1[/"Execute Workflow"/]:::sub
    n2(["Execute Generate a chart tool"]):::trig
    n3["OpenAI - Generate Chart definition with Structured Output"]:::act
    n4["Set response"]:::act
    n5(["When chat message received"]):::trig
    n6["Set Text output"]:::act
    n7["Set Text + Chart output"]:::act
    n8>"AI Agent"]:::ai
    n9>"Window Buffer Memory"]:::ai
    n10>"OpenAI Chat Model Classifier"]:::ai
    n11>"Text Classifier - Chart required?"]:::ai
    n12["User question + Agent initial response"]:::act
    n13>"Information Extractor - User question"]:::ai
    n8 --> n11
    n1 --> n7
    n0 -.-> n8
    n0 -.-> n13
    n9 -.-> n8
    n5 --> n13
    n10 -.-> n11
    n2 --> n3
    n11 --> n12
    n11 --> n6
    n13 --> n8
    n12 --> n1
    n3 --> n4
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
- E-04 'OpenAI - Generate Chart definition with Structured Output' carries a credential id from another instance; reselect it after import
- E-05 'OpenAI - Generate Chart definition with Structured Output' has neither retry nor an error path
- E-05 'OpenAI - Generate Chart definition with Structured Output' has no timeout
- E-04 'AI Agent' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat Model Classifier' carries a credential id from another instance; reselect it after import
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Other_Integrations_and_Use_Cases/Visualize%20your%20SQL%20Agent%20queries%20with%20OpenAI%20and%20Quickchart.io.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
