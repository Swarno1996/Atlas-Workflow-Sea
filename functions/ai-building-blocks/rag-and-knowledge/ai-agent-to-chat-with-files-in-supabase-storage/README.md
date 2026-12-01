# AI Agent To Chat With Files In Supabase Storage

AI Agent To Chat With Files In Supabase Storage. See the sticky notes in the workflow for setup.

**Function:** AI building blocks / rag and knowledge  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** Supabase  
**AI:** AI nodes, OpenAI  
**Credentials to create:** openAiApi, supabaseApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0["Get All files"]:::act
    n1>"Default Data Loader"]:::ai
    n2>"Recursive Character Text Splitter"]:::ai
    n3["Extract Document PDF"]:::act
    n4>"Embeddings OpenAI"]:::ai
    n5["Create File record2"]:::act
    n6{"If"}:::dec
    n7["Get All Files"]:::act
    n8["Download"]:::act
    n9["Loop Over Items"]:::act
    n10(["When clicking ‘Test workflow’"]):::trig
    n11["Aggregate"]:::act
    n12(["When chat message received"]):::trig
    n13>"OpenAI Chat Model1"]:::ai
    n14>"Embeddings OpenAI2"]:::ai
    n15>"OpenAI Chat Model2"]:::ai
    n16>"Vector Store Tool1"]:::ai
    n17{"Switch"}:::dec
    n18>"Insert into Supabase Vectorstore"]:::ai
    n19["Merge"]:::act
    n20>"AI Agent"]:::ai
    n21>"Supabase Vector Store"]:::ai
    n6 -->|yes| n8
    n6 -->|no| n9
    n19 --> n5
    n17 -->|txt| n19
    n17 -->|pdf| n3
    n8 --> n17
    n11 --> n0
    n7 --> n11
    n0 --> n9
    n9 --> n6
    n4 -.-> n18
    n14 -.-> n21
    n13 -.-> n20
    n15 -.-> n16
    n16 -.-> n20
    n5 --> n18
    n1 -.-> n18
    n3 --> n19
    n21 -.-> n16
    n12 --> n20
    n18 --> n9
    n2 -.-> n1
    n10 --> n7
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

- E-04 'Get All files' carries a credential id from another instance; reselect it after import
- E-05 'Get All files' has neither retry nor an error path
- E-05 'Get All files' has no timeout
- E-04 'Embeddings OpenAI' carries a credential id from another instance; reselect it after import
- E-04 'Create File record2' carries a credential id from another instance; reselect it after import
- E-04 'Get All Files' carries a credential id from another instance; reselect it after import
- E-04 'Download' carries a credential id from another instance; reselect it after import
- E-05 'Download' has neither retry nor an error path

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/AI%20Agent%20To%20Chat%20With%20Files%20In%20Supabase%20Storage.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
