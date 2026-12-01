# RAG_Context-Aware Chunking: Google Drive to Pinecone via OpenRouter & Gemini

Implements context-aware chunking for Google Drive documents, sending them to Pinecone for vector storage and using OpenRouter & Gemini for advanced RAG.

**Function:** AI building blocks / rag and knowledge  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** Google Drive  
**AI:** AI nodes, LmChatOpenRouter  
**Credentials to create:** googleDriveOAuth2Api, googlePalmApi, openRouterApi, pineconeApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When clicking ‘Test workflow’"]):::trig
    n1["Loop Over Items"]:::act
    n2>"OpenRouter Chat Model"]:::ai
    n3>"Pinecone Vector Store"]:::ai
    n4>"Embeddings Google Gemini"]:::ai
    n5>"Default Data Loader"]:::ai
    n6>"Recursive Character Text Splitter"]:::ai
    n7["Get Document From Google Drive"]:::act
    n8["Extract Text Data From Google Document"]:::act
    n9[["Split Document Text Into Sections"]]:::code
    n10["Prepare Sections For Looping"]:::act
    n11>"AI Agent - Prepare Context"]:::ai
    n12["Concatenate the context and section text"]:::act
    n1 --> n11
    n5 -.-> n3
    n2 -.-> n11
    n3 --> n1
    n4 -.-> n3
    n11 --> n12
    n10 --> n1
    n7 --> n8
    n6 -.-> n5
    n9 --> n10
    n0 --> n7
    n8 --> n9
    n12 --> n3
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

- E-04 'OpenRouter Chat Model' carries a credential id from another instance; reselect it after import
- E-04 'Pinecone Vector Store' carries a credential id from another instance; reselect it after import
- E-04 'Embeddings Google Gemini' carries a credential id from another instance; reselect it after import
- E-04 'Get Document From Google Drive' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Google_Drive_and_Google_Sheets/RAG_Context-Aware%20Chunking%20_%20Google%20Drive%20to%20Pinecone%20via%20OpenRouter%20%26%20Gemini.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
