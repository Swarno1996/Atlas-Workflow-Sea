# Chat with GitHub OpenAPI Specification using RAG (Pinecone and OpenAI)

Indexing content in the vector database This part of the workflow is responsible for extracting content, generating embeddings and sending them to the Pinecone vector store.

**Function:** AI building blocks / rag and knowledge  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** core nodes only  
**AI:** AI nodes, OpenAI  
**Credentials to create:** openAiApi, pineconeApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When clicking ‘Test workflow’"]):::trig
    n1["HTTP Request"]:::act
    n2>"Pinecone Vector Store"]:::ai
    n3>"Default Data Loader"]:::ai
    n4>"Recursive Character Text Splitter"]:::ai
    n5(["When chat message received"]):::trig
    n6>"AI Agent"]:::ai
    n7>"OpenAI Chat Model"]:::ai
    n8>"Window Buffer Memory"]:::ai
    n9>"Vector Store Tool"]:::ai
    n10>"OpenAI Chat Model1"]:::ai
    n11>"Generate User Query Embedding"]:::ai
    n12>"Pinecone Vector Store (Querying)"]:::ai
    n13>"Generate Embeddings"]:::ai
    n1 --> n2
    n7 -.-> n6
    n9 -.-> n6
    n10 -.-> n9
    n3 -.-> n2
    n13 -.-> n2
    n8 -.-> n6
    n5 --> n6
    n11 -.-> n12
    n12 -.-> n9
    n4 -.-> n3
    n0 --> n1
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

- E-05 'HTTP Request' has neither retry nor an error path
- E-05 'HTTP Request' has no timeout
- E-04 'Pinecone Vector Store' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat Model' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat Model1' carries a credential id from another instance; reselect it after import
- E-04 'Generate User Query Embedding' carries a credential id from another instance; reselect it after import
- E-04 'Pinecone Vector Store (Querying)' carries a credential id from another instance; reselect it after import
- E-04 'Generate Embeddings' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/AI_Research_RAG_and_Data_Analysis/Chat%20with%20GitHub%20API%20Documentation_%20RAG-Powered%20Chatbot%20with%20Pinecone%20%26%20OpenAI.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
