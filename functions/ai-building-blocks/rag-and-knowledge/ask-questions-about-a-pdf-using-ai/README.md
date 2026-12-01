# Ask questions about a PDF using AI

This workflow fetches a PDF from Google Drive, splits it into chunks, embeds the chunks using OpenAI embeddings, and enables chat interactions with the document content.

**Function:** AI building blocks / rag and knowledge  
**Tool:** n8n  
**Trigger:** chatTrigger  
**Apps:** Google Drive  
**AI:** AI nodes, OpenAI  
**Credentials to create:** googleDriveOAuth2Api, openAiApi, pineconeApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0["Google Drive"]:::act
    n1>"Recursive Character Text Splitter"]:::ai
    n2>"Embeddings OpenAI"]:::ai
    n3>"Default Data Loader"]:::ai
    n4>"Question and Answer Chain"]:::ai
    n5>"OpenAI Chat Model"]:::ai
    n6>"Embeddings OpenAI2"]:::ai
    n7>"Vector Store Retriever"]:::ai
    n8>"Read Pinecone Vector Store"]:::ai
    n9>"Insert into Pinecone vector store"]:::ai
    n10(["When clicking 'Chat' button below"]):::trig
    n11(["When clicking 'Test Workflow' button"]):::trig
    n12["Set Google Drive file URL"]:::act
    n0 --> n9
    n2 -.-> n9
    n5 -.-> n4
    n6 -.-> n8
    n3 -.-> n9
    n7 -.-> n4
    n12 --> n0
    n8 -.-> n7
    n1 -.-> n3
    n10 --> n4
    n11 --> n12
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

- E-04 'Google Drive' carries a credential id from another instance; reselect it after import
- E-04 'Embeddings OpenAI' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat Model' carries a credential id from another instance; reselect it after import
- E-04 'Embeddings OpenAI2' carries a credential id from another instance; reselect it after import
- E-04 'Read Pinecone Vector Store' carries a credential id from another instance; reselect it after import
- E-04 'Insert into Pinecone vector store' carries a credential id from another instance; reselect it after import
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/PDF_and_Document_Processing/Ask%20questions%20about%20a%20PDF%20using%20AI.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
