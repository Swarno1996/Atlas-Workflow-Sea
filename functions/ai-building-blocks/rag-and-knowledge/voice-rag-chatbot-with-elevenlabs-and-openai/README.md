# Voice RAG Chatbot with ElevenLabs and OpenAI

Voice RAG Chatbot with ElevenLabs and OpenAI. See the sticky notes in the workflow for setup.

**Function:** AI building blocks / rag and knowledge  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** Google Drive  
**AI:** AI nodes, OpenAI  
**Credentials to create:** googleDriveOAuth2Api, httpHeaderAuth, openAiApi, qdrantApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0>"AI Agent"]:::ai
    n1>"Vector Store Tool"]:::ai
    n2>"Qdrant Vector Store"]:::ai
    n3>"Embeddings OpenAI"]:::ai
    n4(["When clicking ‘Test workflow’"]):::trig
    n5["Create collection"]:::act
    n6["Refresh collection"]:::act
    n7["Get folder"]:::act
    n8["Download Files"]:::act
    n9>"Default Data Loader"]:::ai
    n10>"Token Splitter"]:::ai
    n11>"Qdrant Vector Store1"]:::ai
    n12>"Embeddings OpenAI1"]:::ai
    n13["Respond to ElevenLabs"]:::act
    n14>"OpenAI"]:::ai
    n15(["Listen"]):::trig
    n16>"Window Buffer Memory"]:::ai
    n17>"OpenAI Chat Model"]:::ai
    n15 --> n0
    n14 -.-> n0
    n0 --> n13
    n7 --> n8
    n8 --> n11
    n10 -.-> n9
    n3 -.-> n2
    n17 -.-> n1
    n1 -.-> n0
    n12 -.-> n11
    n6 --> n7
    n9 -.-> n11
    n2 -.-> n1
    n16 -.-> n0
    n4 --> n5
    n4 --> n6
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

- E-04 'Qdrant Vector Store' carries a credential id from another instance; reselect it after import
- E-04 'Embeddings OpenAI' carries a credential id from another instance; reselect it after import
- E-04 'Create collection' carries a credential id from another instance; reselect it after import
- E-05 'Create collection' has neither retry nor an error path
- E-05 'Create collection' has no timeout
- E-04 'Refresh collection' carries a credential id from another instance; reselect it after import
- E-05 'Refresh collection' has neither retry nor an error path
- E-05 'Refresh collection' has no timeout

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/AI%20Voice%20Chatbot%20with%20ElevenLabs%20%26%20OpenAI%20for%20Customer%20Service%20and%20Restaurants.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
