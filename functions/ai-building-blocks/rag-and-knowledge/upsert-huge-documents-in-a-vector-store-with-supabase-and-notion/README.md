# Upsert huge documents in a vector store with Supabase and Notion

Manages large documents by splitting them into chunks, generating embeddings, and upserting them into a Supabase vector store, with Notion serving as the document source.

**Function:** AI building blocks / rag and knowledge  
**Tool:** n8n  
**Trigger:** chatTrigger  
**Apps:** Notion, Supabase  
**AI:** AI nodes, OpenAI  
**Credentials to create:** notionApi, openAiApi, supabaseApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0>"Embeddings OpenAI"]:::ai
    n1>"Token Splitter"]:::ai
    n2["Loop Over Items"]:::act
    n3>"Question and Answer Chain"]:::ai
    n4>"Vector Store Retriever"]:::ai
    n5>"OpenAI Chat Model"]:::ai
    n6(["When chat message received"]):::trig
    n7(["Schedule Trigger"]):::trig
    n8["Limit"]:::act
    n9["Limit1"]:::act
    n10["Delete old embeddings if exist"]:::act
    n11["Get page blocks"]:::act
    n12>"Default Data Loader"]:::ai
    n13["Input Reference"]:::act
    n14(["Notion Trigger"]):::trig
    n15["Get updated pages"]:::act
    n16>"Supabase Vector Store1"]:::ai
    n17>"Supabase Vector Store"]:::ai
    n18["Concatenate to single string"]:::act
    n8 --> n11
    n9 --> n2
    n14 --> n13
    n1 -.-> n12
    n11 --> n18
    n13 --> n2
    n2 --> n10
    n7 --> n15
    n0 -.-> n17
    n0 -.-> n16
    n15 --> n13
    n5 -.-> n3
    n12 -.-> n17
    n17 --> n9
    n16 -.-> n4
    n4 -.-> n3
    n6 --> n3
    n18 --> n17
    n10 --> n8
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
- E-04 'OpenAI Chat Model' carries a credential id from another instance; reselect it after import
- E-04 'Delete old embeddings if exist' carries a credential id from another instance; reselect it after import
- E-04 'Get page blocks' carries a credential id from another instance; reselect it after import
- E-04 'Notion Trigger' carries a credential id from another instance; reselect it after import
- E-04 'Get updated pages' carries a credential id from another instance; reselect it after import
- E-04 'Supabase Vector Store1' carries a credential id from another instance; reselect it after import
- E-04 'Supabase Vector Store' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Notion/Upsert%20huge%20documents%20in%20a%20vector%20store%20with%20Supabase%20and%20Notion.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
