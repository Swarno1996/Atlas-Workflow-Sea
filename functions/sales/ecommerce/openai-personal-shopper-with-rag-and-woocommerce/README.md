# OpenAI Personal Shopper with RAG and WooCommerce

OpenAI Personal Shopper with RAG and WooCommerce. See the sticky notes in the workflow for setup.

**Function:** Sales / ecommerce  
**Tool:** n8n  
**Trigger:** chatTrigger  
**Apps:** Google Drive, WooCommerce  
**AI:** AI nodes, OpenAI  
**Credentials to create:** googleDriveOAuth2Api, httpHeaderAuth, openAiApi, qdrantApi, wooCommerceApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When chat message received"]):::trig
    n1>"Window Buffer Memory"]:::ai
    n2>"Calculator"]:::ai
    n3["Edit Fields"]:::act
    n4>"OpenAI Chat Model"]:::ai
    n5>"RAG"]:::ai
    n6>"Qdrant Vector Store"]:::ai
    n7>"Embeddings OpenAI"]:::ai
    n8>"OpenAI Chat Model1"]:::ai
    n9["personal_shopper"]:::act
    n10>"Information Extractor"]:::ai
    n11>"OpenAI Chat Model2"]:::ai
    n12["Google Drive2"]:::act
    n13["Google Drive1"]:::act
    n14>"Embeddings OpenAI3"]:::ai
    n15>"Default Data Loader2"]:::ai
    n16>"Token Splitter1"]:::ai
    n17(["When clicking ‘Test workflow’"]):::trig
    n18["HTTP Request"]:::act
    n19>"Qdrant Vector Store1"]:::ai
    n20>"AI Agent"]:::ai
    n5 -.-> n20
    n2 -.-> n20
    n3 --> n10
    n18 --> n12
    n13 --> n19
    n12 --> n13
    n16 -.-> n15
    n9 -.-> n20
    n7 -.-> n6
    n4 -.-> n20
    n14 -.-> n19
    n8 -.-> n5
    n11 -.-> n10
    n6 -.-> n5
    n15 -.-> n19
    n1 -.-> n20
    n10 --> n20
    n0 --> n3
    n17 --> n18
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

- E-04 'OpenAI Chat Model' carries a credential id from another instance; reselect it after import
- E-04 'Qdrant Vector Store' carries a credential id from another instance; reselect it after import
- E-04 'Embeddings OpenAI' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat Model1' carries a credential id from another instance; reselect it after import
- E-04 'personal_shopper' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat Model2' carries a credential id from another instance; reselect it after import
- E-04 'Google Drive2' carries a credential id from another instance; reselect it after import
- E-04 'Google Drive1' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/Personal%20Shopper%20Chatbot%20for%20WooCommerce%20with%20RAG%20using%20Google%20Drive%20and%20openAI.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
