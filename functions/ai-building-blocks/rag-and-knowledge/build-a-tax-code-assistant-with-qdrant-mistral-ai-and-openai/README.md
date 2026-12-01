# Build a Tax Code Assistant with Qdrant, Mistral.ai and OpenAI

Build a Tax Code Assistant with Qdrant, Mistral.ai and OpenAI. See the sticky notes in the workflow for setup.

**Function:** AI building blocks / rag and knowledge  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** Compression  
**AI:** AI nodes, OpenAI  
**Credentials to create:** mistralCloudApi, openAiApi, qdrantApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When clicking ‘Test workflow’"]):::trig
    n1>"Embeddings Mistral Cloud"]:::ai
    n2>"Default Data Loader"]:::ai
    n3>"Recursive Character Text Splitter"]:::ai
    n4["Get Tax Code Zip File"]:::act
    n5["Extract Zip Files"]:::act
    n6["Files as Items"]:::act
    n7["Extract PDF Contents"]:::act
    n8["Extract From Chapter"]:::act
    n9["Map To Sections"]:::act
    n10(["Execute Workflow Trigger"]):::trig
    n11["Get Mistral Embeddings"]:::act
    n12["Content Chunking @ 50k Chars"]:::act
    n13["Split Out Chunks"]:::act
    n14["For Each Section..."]:::act
    n15["Sections To List"]:::act
    n16["Only Valid Sections"]:::act
    n17["Use Qdrant Search API1"]:::act
    n18["Use Qdrant Scroll API"]:::act
    n19["Get Search Response"]:::act
    n20>"Qdrant Vector Store"]:::ai
    n21>"AI Agent"]:::ai
    n22>"Window Buffer Memory"]:::ai
    n23(["When chat message received"]):::trig
    n24>"Window Buffer Memory1"]:::ai
    n25>"OpenAI Chat Model"]:::ai
    n26["1sec"]:::act
    n27>"Ask Tool"]:::ai
    n28>"Search Tool"]:::ai
    n29{"Switch"}:::dec
    n30["Get Ask Response"]:::act
    n26 --> n14
    n29 -->|ask_tool| n11
    n29 -->|search_tool| n18
    n27 -.-> n21
    n28 -.-> n21
    n6 --> n7
    n9 --> n15
    n15 --> n16
    n13 --> n20
    n5 --> n6
    n25 -.-> n21
    n2 -.-> n20
    n14 --> n12
    n16 --> n14
    n20 --> n26
    n8 --> n9
    n7 --> n8
    n22 -.-> n21
    n4 --> n5
    n18 --> n19
    n24 -.-> n23
    n11 --> n17
    n17 --> n30
    n1 -.-> n20
    n10 --> n29
    n23 --> n21
    n12 --> n13
    n3 -.-> n2
    n0 --> n4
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
- E-05 'Get Tax Code Zip File' has neither retry nor an error path
- E-05 'Get Tax Code Zip File' has no timeout
- E-04 'Get Mistral Embeddings' carries a credential id from another instance; reselect it after import
- E-05 'Get Mistral Embeddings' has neither retry nor an error path
- E-05 'Get Mistral Embeddings' has no timeout
- E-04 'Use Qdrant Search API1' carries a credential id from another instance; reselect it after import
- E-05 'Use Qdrant Search API1' has neither retry nor an error path

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/AI_Research_RAG_and_Data_Analysis/Build%20a%20Tax%20Code%20Assistant%20with%20Qdrant%2C%20Mistral.ai%20and%20OpenAI.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
