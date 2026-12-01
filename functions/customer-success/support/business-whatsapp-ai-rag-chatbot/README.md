# Business WhatsApp AI RAG Chatbot

Business WhatsApp AI RAG Chatbot. See the sticky notes in the workflow for setup.

**Function:** Customer success and support / support  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** Google Drive, WhatsApp  
**AI:** AI nodes, OpenAI  
**Credentials to create:** googleDriveOAuth2Api, httpHeaderAuth, openAiApi, qdrantApi, whatsAppApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0["Respond to Webhook"]:::act
    n1>"AI Agent"]:::ai
    n2>"OpenAI Chat Model"]:::ai
    n3(["When clicking ‘Test workflow’"]):::trig
    n4>"Qdrant Vector Store"]:::ai
    n5["Create collection"]:::act
    n6["Refresh collection"]:::act
    n7["Get folder"]:::act
    n8["Download Files"]:::act
    n9>"Embeddings OpenAI"]:::ai
    n10>"Default Data Loader"]:::ai
    n11>"Token Splitter"]:::ai
    n12(["Verify"]):::trig
    n13(["Respond"]):::trig
    n14{"is Message?"}:::dec
    n15["Only message"]:::act
    n16["Send"]:::act
    n17>"Window Buffer Memory"]:::ai
    n12 --> n0
    n13 --> n14
    n1 --> n16
    n7 --> n8
    n14 -->|yes| n1
    n14 -->|no| n15
    n8 --> n4
    n11 -.-> n10
    n9 -.-> n4
    n2 -.-> n1
    n6 --> n7
    n10 -.-> n4
    n17 -.-> n1
    n3 --> n5
    n3 --> n6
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
- E-04 'Qdrant Vector Store' carries a credential id from another instance; reselect it after import
- E-04 'Create collection' carries a credential id from another instance; reselect it after import
- E-05 'Create collection' has neither retry nor an error path
- E-05 'Create collection' has no timeout
- E-04 'Refresh collection' carries a credential id from another instance; reselect it after import
- E-05 'Refresh collection' has neither retry nor an error path
- E-05 'Refresh collection' has no timeout

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/WhatsApp/Complete%20business%20WhatsApp%20AI-Powered%20RAG%20Chatbot%20using%20OpenAI.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
