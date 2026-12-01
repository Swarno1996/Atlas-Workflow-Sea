# Build a Financial Documents Assistant using Qdrant and Mistral.ai

Build a Financial Documents Assistant using Qdrant and Mistral.ai. See the sticky notes in the workflow for setup.

**Function:** Operations, HR and finance / finance  
**Tool:** n8n  
**Trigger:** localFileTrigger  
**Apps:** LocalFile, ReadWriteFile  
**AI:** AI nodes, LmChatMistralCloud  
**Credentials to create:** mistralCloudApi, qdrantApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Local File Trigger"]):::trig
    n1(["When clicking Test workflow"]):::trig
    n2["Set Variables"]:::act
    n3["Read File"]:::act
    n4>"Embeddings Mistral Cloud"]:::ai
    n5>"Default Data Loader"]:::ai
    n6>"Recursive Character Text Splitter"]:::ai
    n7["Prepare Embedding Document"]:::act
    n8(["Chat Trigger"]):::trig
    n9>"Question and Answer Chain"]:::ai
    n10>"Mistral Cloud Chat Model"]:::ai
    n11>"Vector Store Retriever"]:::ai
    n12>"Embeddings Mistral Cloud1"]:::ai
    n13["Remap for File_Added Flow"]:::act
    n14["Search For Existing Point"]:::act
    n15{"Has Existing Point?"}:::dec
    n16["Delete Existing Point"]:::act
    n17["Search For Existing Point1"]:::act
    n18{"Has Existing Point?1"}:::dec
    n19["Delete Existing Point1"]:::act
    n20{"Handle File Event"}:::dec
    n21>"Qdrant Vector Store"]:::ai
    n22>"Qdrant Vector Store1"]:::ai
    n3 --> n7
    n8 --> n9
    n2 --> n20
    n20 -->|file_deleted| n14
    n20 -->|file_changed| n17
    n20 -->|file_added| n3
    n0 --> n2
    n5 -.-> n21
    n15 -->|yes| n19
    n18 -->|yes| n16
    n22 -.-> n11
    n16 --> n13
    n11 -.-> n9
    n4 -.-> n21
    n10 -.-> n9
    n12 -.-> n22
    n13 --> n3
    n14 --> n15
    n7 --> n21
    n17 --> n18
    n1 --> n2
    n6 -.-> n5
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

- E-04 'Embeddings Mistral Cloud' carries a credential id from another instance; reselect it after import
- E-04 'Mistral Cloud Chat Model' carries a credential id from another instance; reselect it after import
- E-04 'Embeddings Mistral Cloud1' carries a credential id from another instance; reselect it after import
- E-04 'Search For Existing Point' carries a credential id from another instance; reselect it after import
- E-05 'Search For Existing Point' has neither retry nor an error path
- E-05 'Search For Existing Point' has no timeout
- E-04 'Delete Existing Point' carries a credential id from another instance; reselect it after import
- E-05 'Delete Existing Point' has neither retry nor an error path

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/AI_Research_RAG_and_Data_Analysis/Build%20a%20Financial%20Documents%20Assistant%20using%20Qdrant%20and%20Mistral.ai.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
