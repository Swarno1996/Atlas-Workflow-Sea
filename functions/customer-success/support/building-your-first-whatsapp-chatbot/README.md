# Building Your First WhatsApp Chatbot

Building Your First WhatsApp Chatbot. See the sticky notes in the workflow for setup.

**Function:** Customer success and support / support  
**Tool:** n8n  
**Trigger:** whatsAppTrigger  
**Apps:** WhatsApp  
**AI:** AI nodes, OpenAI  
**Credentials to create:** openAiApi, whatsAppApi, whatsAppTriggerApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["WhatsApp Trigger"]):::trig
    n1>"OpenAI Chat Model"]:::ai
    n2>"Window Buffer Memory"]:::ai
    n3>"Vector Store Tool"]:::ai
    n4>"Embeddings OpenAI"]:::ai
    n5>"OpenAI Chat Model1"]:::ai
    n6(["When clicking ‘Test workflow’"]):::trig
    n7>"Embeddings OpenAI1"]:::ai
    n8>"Default Data Loader"]:::ai
    n9>"Recursive Character Text Splitter"]:::ai
    n10["Extract from File"]:::act
    n11["get Product Brochure"]:::act
    n12["Reply To User"]:::act
    n13["Reply To User1"]:::act
    n14>"Product Catalogue"]:::ai
    n15>"Create Product Catalogue"]:::ai
    n16{"Handle Message Types"}:::dec
    n17>"AI Sales Agent"]:::ai
    n17 --> n12
    n0 --> n16
    n4 -.-> n14
    n10 --> n15
    n1 -.-> n17
    n14 -.-> n3
    n3 -.-> n17
    n7 -.-> n15
    n5 -.-> n3
    n8 -.-> n15
    n16 -->|Supported| n17
    n16 -->|Not Supported| n13
    n2 -.-> n17
    n11 --> n10
    n9 -.-> n8
    n6 --> n11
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

- E-04 'WhatsApp Trigger' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat Model' carries a credential id from another instance; reselect it after import
- E-04 'Embeddings OpenAI' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat Model1' carries a credential id from another instance; reselect it after import
- E-04 'Embeddings OpenAI1' carries a credential id from another instance; reselect it after import
- E-05 'get Product Brochure' has neither retry nor an error path
- E-05 'get Product Brochure' has no timeout
- E-04 'Reply To User' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/WhatsApp/Building%20Your%20First%20WhatsApp%20Chatbot.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
