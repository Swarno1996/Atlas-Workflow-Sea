# TeleBot_KnowledgeHub

TeleBot_KnowledgeHub. See the sticky notes in the workflow for setup.

**Function:** AI building blocks / rag and knowledge  
**Tool:** n8n  
**Trigger:** formTrigger  
**Apps:** Telegram  
**AI:** AI nodes, LmChatGroq  
**Credentials to create:** groqApi, huggingFaceApi, telegramApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0>"Simple Memory"]:::ai
    n1>"Retrieve documents"]:::ai
    n2>"Recursive Character Text Splitter"]:::ai
    n3>"Simple Vector Store"]:::ai
    n4>"Default Data Loader1"]:::ai
    n5["Get a chat1"]:::act
    n6(["Upload your file here"]):::trig
    n7>"AI Agent1"]:::ai
    n8>"Groq Chat Model"]:::ai
    n9>"Embeddings HuggingFace Inference"]:::ai
    n10["Reply in Telegram1"]:::act
    n11(["Telegram Message Trigger1"]):::trig
    n12>"Embeddings HuggingFace Inference1"]:::ai
    n0 -.-> n7
    n1 -.-> n7
    n2 -.-> n4
    n4 -.-> n3
    n5 --> n7
    n6 --> n3
    n7 --> n10
    n8 -.-> n7
    n9 -.-> n3
    n11 --> n5
    n12 -.-> n1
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

- E-04 'Get a chat1' carries a credential id from another instance; reselect it after import
- E-04 'Groq Chat Model' carries a credential id from another instance; reselect it after import
- E-04 'Embeddings HuggingFace Inference' carries a credential id from another instance; reselect it after import
- E-04 'Reply in Telegram1' carries a credential id from another instance; reselect it after import
- E-04 'Telegram Message Trigger1' carries a credential id from another instance; reselect it after import
- E-04 'Embeddings HuggingFace Inference1' carries a credential id from another instance; reselect it after import
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Telegram/TeleBot_KnowledgeHub.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
