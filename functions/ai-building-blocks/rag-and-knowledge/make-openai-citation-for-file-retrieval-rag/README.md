# Make OpenAI Citation for File Retrieval RAG

Within N8N, there will be a chat button to test Make OpenAI Citation for File Retrieval RAG Use case In this example, we will ensure that all texts from the OpenAI assistant search for citations and sources in the vector store files.

**Function:** AI building blocks / rag and knowledge  
**Tool:** n8n  
**Trigger:** chatTrigger  
**Apps:** core nodes only  
**AI:** AI nodes  
**Credentials to create:** openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0["Aggregate"]:::act
    n1>"Window Buffer Memory"]:::ai
    n2(["Create a simple Trigger to have the Chat button within N8N"]):::trig
    n3>"OpenAI Assistant with Vector Store"]:::ai
    n4["Get ALL Thread Content"]:::act
    n5["Split all message iterations from a thread"]:::act
    n6["Split all content from a single message"]:::act
    n7["Split all citations from a single message"]:::act
    n8["Retrieve file name from a file ID"]:::act
    n9["Regularize output"]:::act
    n10["Optional Markdown to HTML"]:::act
    n11[["Finnaly format the output"]]:::code
    n0 --> n11
    n9 --> n0
    n1 -.-> n3
    n4 --> n5
    n11 --> n10
    n8 --> n9
    n3 --> n4
    n6 --> n7
    n7 --> n8
    n5 --> n6
    n2 --> n3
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

- E-04 'OpenAI Assistant with Vector Store' carries a credential id from another instance; reselect it after import
- E-04 'Get ALL Thread Content' carries a credential id from another instance; reselect it after import
- E-05 'Get ALL Thread Content' has neither retry nor an error path
- E-05 'Get ALL Thread Content' has no timeout
- E-04 'Retrieve file name from a file ID' carries a credential id from another instance; reselect it after import
- E-05 'Retrieve file name from a file ID' has no timeout

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/AI_Research_RAG_and_Data_Analysis/Make%20OpenAI%20Citation%20for%20File%20Retrieval%20RAG.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
