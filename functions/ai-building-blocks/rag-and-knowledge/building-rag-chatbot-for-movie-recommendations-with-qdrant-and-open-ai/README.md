# Building RAG Chatbot for Movie Recommendations with Qdrant and Open AI

Tool, calling Qdrant's recommendation API based on user's request, transformed by AI agent Uploading data (movies and their descriptions) to Qdrant Vector Store

**Function:** AI building blocks / rag and knowledge  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** Github  
**AI:** AI nodes, OpenAI  
**Credentials to create:** githubApi, openAiApi, qdrantApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When clicking ‘Test workflow’"]):::trig
    n1["GitHub"]:::act
    n2["Extract from File"]:::act
    n3>"Embeddings OpenAI"]:::ai
    n4>"Default Data Loader"]:::ai
    n5>"Token Splitter"]:::ai
    n6>"Qdrant Vector Store"]:::ai
    n7(["When chat message received"]):::trig
    n8>"OpenAI Chat Model"]:::ai
    n9>"Call n8n Workflow Tool"]:::ai
    n10>"Window Buffer Memory"]:::ai
    n11(["Execute Workflow Trigger"]):::trig
    n12["Merge"]:::act
    n13["Split Out"]:::act
    n14["Split Out1"]:::act
    n15["Merge1"]:::act
    n16["Aggregate"]:::act
    n17>"AI Agent"]:::ai
    n18["Embedding Recommendation Request with Open AI"]:::act
    n19["Embedding Anti-Recommendation Request with Open AI"]:::act
    n20["Extracting Embedding"]:::act
    n21["Extracting Embedding1"]:::act
    n22["Calling Qdrant Recommendation API"]:::act
    n23["Retrieving Recommended Movies Meta Data"]:::act
    n24["Selecting Fields Relevant for Agent"]:::act
    n12 --> n22
    n1 --> n2
    n15 --> n24
    n13 --> n15
    n14 --> n15
    n5 -.-> n4
    n3 -.-> n6
    n2 --> n6
    n8 -.-> n17
    n4 -.-> n6
    n20 --> n12
    n10 -.-> n17
    n21 --> n12
    n9 -.-> n17
    n11 --> n18
    n11 --> n19
    n7 --> n17
    n22 --> n23
    n22 --> n14
    n0 --> n1
    n24 --> n16
    n23 --> n13
    n18 --> n20
    n19 --> n21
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

- E-04 'GitHub' carries a credential id from another instance; reselect it after import
- E-04 'Embeddings OpenAI' carries a credential id from another instance; reselect it after import
- E-04 'Qdrant Vector Store' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat Model' carries a credential id from another instance; reselect it after import
- E-04 'Embedding Recommendation Request with Open AI' carries a credential id from another instance; reselect it after import
- E-05 'Embedding Recommendation Request with Open AI' has neither retry nor an error path
- E-05 'Embedding Recommendation Request with Open AI' has no timeout
- E-04 'Embedding Anti-Recommendation Request with Open AI' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/AI_Research_RAG_and_Data_Analysis/Building%20RAG%20Chatbot%20for%20Movie%20Recommendations%20with%20Qdrant%20and%20Open%20AI.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
