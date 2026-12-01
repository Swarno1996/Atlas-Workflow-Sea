# Breakdown Documents into Study Notes using Templating MistralAI and Qdrant

This workflow triggers on new files, processes documents with MistralAI embeddings, and stores data in Qdrant vector store for study note generation.

**Function:** AI building blocks / rag and knowledge  
**Tool:** n8n  
**Trigger:** localFileTrigger  
**Apps:** LocalFile, ReadWriteFile  
**AI:** AI nodes, LmChatMistralCloud  
**Credentials to create:** mistralCloudApi, qdrantApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Local File Trigger"]):::trig
    n1>"Default Data Loader"]:::ai
    n2>"Recursive Character Text Splitter"]:::ai
    n3>"Embeddings Mistral Cloud"]:::ai
    n4>"Mistral Cloud Chat Model"]:::ai
    n5>"Mistral Cloud Chat Model1"]:::ai
    n6["Prep Incoming Doc"]:::act
    n7["Settings"]:::act
    n8["Merge"]:::act
    n9["Get Doc Types"]:::act
    n10["Split Out Doc Types"]:::act
    n11["For Each Doc Type..."]:::act
    n12>"Item List Output Parser"]:::ai
    n13>"Vector Store Retriever"]:::ai
    n14>"Embeddings Mistral Cloud1"]:::ai
    n15>"Qdrant Vector Store1"]:::ai
    n16>"Mistral Cloud Chat Model2"]:::ai
    n17["Split Out"]:::act
    n18["Aggregate"]:::act
    n19>"Mistral Cloud Chat Model3"]:::ai
    n20>"Discover"]:::ai
    n21["2secs"]:::act
    n22["Get Generated Documents"]:::act
    n23>"Generate"]:::ai
    n24["Prep For AI"]:::act
    n25["To Binary"]:::act
    n26["Export to Folder"]:::act
    n27{"Get FileType"}:::dec
    n28["Import File"]:::act
    n29["Extract from PDF"]:::act
    n30["Extract from DOCX"]:::act
    n31["Extract from TEXT"]:::act
    n32>"Summarization Chain"]:::ai
    n33>"Qdrant Vector Store"]:::ai
    n34>"Interview"]:::ai
    n21 --> n11
    n8 --> n24
    n20 --> n18
    n23 --> n21
    n7 --> n28
    n18 --> n23
    n34 --> n17
    n17 --> n20
    n25 --> n26
    n28 --> n27
    n24 --> n9
    n27 -->|pdf| n29
    n27 -->|docx| n30
    n27 -->|everything else| n31
    n9 --> n10
    n29 --> n6
    n30 --> n6
    n31 --> n6
    n6 --> n33
    n6 --> n32
    n0 --> n7
    n1 -.-> n33
    n33 --> n8
    n10 --> n11
    n32 --> n8
    n11 --> n22
    n11 --> n34
    n15 -.-> n13
    n13 -.-> n20
    n22 --> n25
    n12 -.-> n34
    n3 -.-> n33
    n4 -.-> n34
    n14 -.-> n15
    n5 -.-> n32
    n16 -.-> n20
    n19 -.-> n23
    n2 -.-> n1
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
- E-04 'Mistral Cloud Chat Model1' carries a credential id from another instance; reselect it after import
- E-04 'Embeddings Mistral Cloud1' carries a credential id from another instance; reselect it after import
- E-04 'Qdrant Vector Store1' carries a credential id from another instance; reselect it after import
- E-04 'Mistral Cloud Chat Model2' carries a credential id from another instance; reselect it after import
- E-04 'Mistral Cloud Chat Model3' carries a credential id from another instance; reselect it after import
- E-04 'Qdrant Vector Store' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/PDF_and_Document_Processing/Breakdown%20Documents%20into%20Study%20Notes%20using%20Templating%20MistralAI%20and%20Qdrant.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
