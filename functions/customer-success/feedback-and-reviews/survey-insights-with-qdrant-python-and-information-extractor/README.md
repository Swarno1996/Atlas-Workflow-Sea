# Survey Insights with Qdrant, Python and Information Extractor

Survey Insights with Qdrant, Python and Information Extractor. See the sticky notes in the workflow for setup.

**Function:** Customer success and support / feedback and reviews  
**Tool:** n8n  
**Trigger:** executeWorkflowTrigger  
**Apps:** Google Sheets  
**AI:** AI nodes, OpenAI  
**Credentials to create:** googleSheetsOAuth2Api, openAiApi, qdrantApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0>"Embeddings OpenAI"]:::ai
    n1>"Default Data Loader"]:::ai
    n2["Convert to Question Answer Pairs"]:::act
    n3>"Recursive Character Text Splitter"]:::ai
    n4["Get Survey Results"]:::act
    n5["Get Survey Headers"]:::act
    n6["Extract Questions"]:::act
    n7["Questions to List"]:::act
    n8["Find All Answers"]:::act
    n9["Get Payload of Points"]:::act
    n10["Clusters To List"]:::act
    n11["Set Variables"]:::act
    n12>"OpenAI Chat Model"]:::ai
    n13["Prep Output For Export"]:::act
    n14["Export To Sheets"]:::act
    n15["Export To Sheets1"]:::act
    n16["For Each Question..."]:::act
    n17[/"Trigger Insights"/]:::sub
    n18["Prep Values For Trigger"]:::act
    n19(["Execute Workflow Trigger"]):::trig
    n20["Create Insights Sheet"]:::act
    n21["Prep Values For Export"]:::act
    n22["QA Pairs to List"]:::act
    n23{"Has Clusters?"}:::dec
    n24(["When clicking ‘Test workflow’"]):::trig
    n25["Get Sheet Details"]:::act
    n26["Only Clusters With 3+ points"]:::act
    n27[["Apply K-means Clustering Algorithm"]]:::code
    n28>"Qdrant Vector Store"]:::ai
    n29>"Survey Insights Agent"]:::ai
    n23 -->|yes| n10
    n23 -->|no| n21
    n11 --> n20
    n10 --> n26
    n14 --> n16
    n8 --> n27
    n22 --> n28
    n0 -.-> n28
    n15 --> n16
    n6 --> n7
    n25 --> n11
    n12 -.-> n29
    n7 --> n16
    n5 --> n6
    n4 --> n2
    n1 -.-> n28
    n28 --> n18
    n16 --> n8
    n20 --> n5
    n9 --> n29
    n29 --> n13
    n13 --> n14
    n21 --> n15
    n18 --> n17
    n19 --> n25
    n26 --> n9
    n2 --> n22
    n3 -.-> n1
    n24 --> n4
    n27 --> n23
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
- E-04 'Get Survey Results' carries a credential id from another instance; reselect it after import
- E-04 'Get Survey Headers' carries a credential id from another instance; reselect it after import
- E-04 'Find All Answers' carries a credential id from another instance; reselect it after import
- E-05 'Find All Answers' has neither retry nor an error path
- E-05 'Find All Answers' has no timeout
- E-04 'Get Payload of Points' carries a credential id from another instance; reselect it after import
- E-05 'Get Payload of Points' has neither retry nor an error path

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/AI_Research_RAG_and_Data_Analysis/Survey%20Insights%20with%20Qdrant%2C%20Python%20and%20Information%20Extractor.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
