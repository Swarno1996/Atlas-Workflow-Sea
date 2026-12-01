# AI Crew to Automate Fundamental Stock Analysis - Q&A Workflow

Stock analysis automation.

**Function:** Research and intelligence / web research  
**Tool:** n8n  
**Trigger:** manualChatTrigger  
**Apps:** Google Drive  
**AI:** AI nodes, OpenAI  
**Credentials to create:** googleDriveOAuth2Api, openAiApi, qdrantApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0>"Embeddings OpenAI1"]:::ai
    n1(["On new manual Chat Message"]):::trig
    n2>"Retrieval QA Chain"]:::ai
    n3["Respond to Webhook"]:::act
    n4>"Vector Store Retriever"]:::ai
    n5(["Webhook1"]):::trig
    n6(["When clicking Execute Workflow"]):::trig
    n7["Google Drive"]:::act
    n8>"Binary to Document"]:::ai
    n9>"Recursive Character Text Splitter"]:::ai
    n10>"Embeddings OpenAI"]:::ai
    n11>"Qdrant Vector Store"]:::ai
    n12>"Qdrant Vector Store1"]:::ai
    n13>"OpenAI Chat Model"]:::ai
    n5 --> n2
    n7 --> n11
    n10 -.-> n11
    n13 -.-> n2
    n8 -.-> n11
    n0 -.-> n12
    n2 --> n3
    n12 -.-> n4
    n4 -.-> n2
    n1 --> n2
    n6 --> n7
    n9 -.-> n8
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

- E-04 'Embeddings OpenAI1' carries a credential id from another instance; reselect it after import
- E-06 webhook 'Webhook1' has no authentication; add header auth or verify a signature in code
- E-04 'Google Drive' carries a credential id from another instance; reselect it after import
- E-04 'Embeddings OpenAI' carries a credential id from another instance; reselect it after import
- E-04 'Qdrant Vector Store' carries a credential id from another instance; reselect it after import
- E-04 'Qdrant Vector Store1' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat Model' carries a credential id from another instance; reselect it after import
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/AI%20Crew%20to%20Automate%20Fundamental%20Stock%20Analysis%20-%20Q%26A%20Workflow.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
