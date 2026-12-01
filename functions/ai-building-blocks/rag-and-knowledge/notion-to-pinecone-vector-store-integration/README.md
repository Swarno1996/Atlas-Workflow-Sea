# Notion to Pinecone Vector Store Integration

Integrates Notion with Pinecone, allowing Notion pages to be converted into vector embeddings and stored in Pinecone for advanced search and retrieval.

**Function:** AI building blocks / rag and knowledge  
**Tool:** n8n  
**Trigger:** notionTrigger  
**Apps:** Notion  
**AI:** AI nodes  
**Credentials to create:** googlePalmApi, notionApi, pineconeApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0>"Token Splitter"]:::ai
    n1(["Notion - Page Added Trigger"]):::trig
    n2["Notion - Retrieve Page Content"]:::act
    n3["Filter Non-Text Content"]:::act
    n4["Summarize - Concatenate Notion's blocks content"]:::act
    n5>"Create metadata and load content"]:::ai
    n6>"Embeddings Google Gemini"]:::ai
    n7>"Pinecone Vector Store"]:::ai
    n0 -.-> n5
    n3 --> n4
    n6 -.-> n7
    n1 --> n2
    n2 --> n3
    n5 -.-> n7
    n4 --> n7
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

- E-04 'Notion - Page Added Trigger' carries a credential id from another instance; reselect it after import
- E-04 'Notion - Retrieve Page Content' carries a credential id from another instance; reselect it after import
- E-04 'Embeddings Google Gemini' carries a credential id from another instance; reselect it after import
- E-04 'Pinecone Vector Store' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Notion/Notion%20to%20Pinecone%20Vector%20Store%20Integration.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
