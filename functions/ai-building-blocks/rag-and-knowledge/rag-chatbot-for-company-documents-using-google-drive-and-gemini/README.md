# RAG Chatbot for Company Documents using Google Drive and Gemini

Creates a Retrieval-Augmented Generation (RAG) chatbot that answers questions based on company documents stored in Google Drive, leveraging Google Gemini.

**Function:** AI building blocks / rag and knowledge  
**Tool:** n8n  
**Trigger:** googleDriveTrigger  
**Apps:** Google Drive  
**AI:** AI nodes, Google Gemini  
**Credentials to create:** googleDriveOAuth2Api, googlePalmApi, pineconeApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0>"Pinecone Vector Store"]:::ai
    n1>"Embeddings Google Gemini"]:::ai
    n2>"Default Data Loader"]:::ai
    n3>"Recursive Character Text Splitter"]:::ai
    n4>"AI Agent"]:::ai
    n5>"Vector Store Tool"]:::ai
    n6>"Pinecone Vector Store (Retrieval)"]:::ai
    n7>"Embeddings Google Gemini (retrieval)"]:::ai
    n8["Download File From Google Drive"]:::act
    n9(["Google Drive File Updated"]):::trig
    n10(["Google Drive File Created"]):::trig
    n11>"Window Buffer Memory"]:::ai
    n12(["When chat message received"]):::trig
    n13>"Google Gemini Chat Model"]:::ai
    n14>"Google Gemini Chat Model (retrieval)"]:::ai
    n5 -.-> n4
    n2 -.-> n0
    n11 -.-> n4
    n1 -.-> n0
    n13 -.-> n4
    n10 --> n8
    n9 --> n8
    n12 --> n4
    n8 --> n0
    n6 -.-> n5
    n3 -.-> n2
    n7 -.-> n6
    n14 -.-> n5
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

- E-04 'Pinecone Vector Store' carries a credential id from another instance; reselect it after import
- E-04 'Embeddings Google Gemini' carries a credential id from another instance; reselect it after import
- E-04 'Pinecone Vector Store (Retrieval)' carries a credential id from another instance; reselect it after import
- E-04 'Embeddings Google Gemini (retrieval)' carries a credential id from another instance; reselect it after import
- E-04 'Download File From Google Drive' carries a credential id from another instance; reselect it after import
- E-04 'Google Drive File Updated' carries a credential id from another instance; reselect it after import
- E-04 'Google Drive File Created' carries a credential id from another instance; reselect it after import
- E-04 'Google Gemini Chat Model' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Google_Drive_and_Google_Sheets/RAG%20Chatbot%20for%20Company%20Documents%20using%20Google%20Drive%20and%20Gemini.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
