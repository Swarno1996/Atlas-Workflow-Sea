# Chat with PDF docs using AI (quoting sources)

This workflow enables chat interactions with PDF documents, allowing users to ask questions and receive answers with quoted sources from the document.

**Function:** AI building blocks / rag and knowledge  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** Google Drive  
**AI:** AI nodes, OpenAI  
**Credentials to create:** googleDriveOAuth2Api, openAiApi, pineconeApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When clicking Execute Workflow"]):::trig
    n1>"Embeddings OpenAI"]:::ai
    n2>"Default Data Loader"]:::ai
    n3["Set file URL in Google Drive"]:::act
    n4[["Add in metadata"]]:::code
    n5["Download file"]:::act
    n6(["Chat Trigger"]):::trig
    n7[["Prepare chunks"]]:::code
    n8>"Embeddings OpenAI2"]:::ai
    n9>"OpenAI Chat Model"]:::ai
    n10["Set max chunks to send to model"]:::act
    n11>"Structured Output Parser"]:::ai
    n12["Compose citations"]:::act
    n13["Generate response"]:::act
    n14>"Answer the query based on chunks"]:::ai
    n15>"Get top chunks matching query"]:::ai
    n16>"Add to Pinecone vector store"]:::ai
    n17>"Recursive Character Text Splitter"]:::ai
    n6 --> n10
    n5 --> n4
    n7 --> n14
    n4 --> n16
    n12 --> n13
    n1 -.-> n16
    n9 -.-> n14
    n8 -.-> n15
    n2 -.-> n16
    n11 -.-> n14
    n3 --> n5
    n15 --> n7
    n10 --> n15
    n14 --> n12
    n0 --> n3
    n17 -.-> n2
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

- E-04 'Embeddings OpenAI' carries a credential id from another instance; reselect it after import
- E-04 'Download file' carries a credential id from another instance; reselect it after import
- E-04 'Embeddings OpenAI2' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat Model' carries a credential id from another instance; reselect it after import
- E-04 'Get top chunks matching query' carries a credential id from another instance; reselect it after import
- E-04 'Add to Pinecone vector store' carries a credential id from another instance; reselect it after import
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/PDF_and_Document_Processing/Chat%20with%20PDF%20docs%20using%20AI%20%28quoting%20sources%29.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
