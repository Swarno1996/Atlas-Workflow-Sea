# Chat with a Google Sheet using AI

Allows users to interact with and query data within a Google Sheet using natural language via an AI model, making data analysis more accessible.

**Function:** Revenue operations and data / data and sync  
**Tool:** n8n  
**Trigger:** executeWorkflowTrigger  
**Apps:** Google Sheets  
**AI:** AI nodes, OpenAI  
**Credentials to create:** googleSheetsOAuth2Api, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Execute Workflow Trigger"]):::trig
    n1["Get Google sheet contents"]:::act
    n2["Set Google Sheet URL"]:::act
    n3["Get column names"]:::act
    n4[["Prepare output"]]:::code
    n5>"List columns tool"]:::ai
    n6>"Get customer tool"]:::ai
    n7>"Get column values tool"]:::ai
    n8["Prepare column data"]:::act
    n9["Filter"]:::act
    n10{"Check operation"}:::dec
    n11>"OpenAI Chat Model"]:::ai
    n12(["Chat Trigger"]):::trig
    n13>"AI Agent"]:::ai
    n9 --> n4
    n12 --> n13
    n10 -->|col names| n3
    n10 -->|col values| n8
    n10 -->|rows| n9
    n3 --> n4
    n6 -.-> n13
    n5 -.-> n13
    n11 -.-> n13
    n8 --> n4
    n2 --> n1
    n7 -.-> n13
    n0 --> n2
    n1 --> n10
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

- E-04 'Get Google sheet contents' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat Model' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Google_Drive_and_Google_Sheets/Chat%20with%20a%20Google%20Sheet%20using%20AI.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
