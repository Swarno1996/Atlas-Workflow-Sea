# Customer Insights with Qdrant, Python and Information Extractor

Customer Insights with Qdrant, Python and Information Extractor. See the sticky notes in the workflow for setup.

**Function:** Customer success and support / feedback and reviews  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** Google Sheets  
**AI:** AI nodes, OpenAI  
**Credentials to create:** googleSheetsOAuth2Api, openAiApi, qdrantApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When clicking ‘Test workflow’"]):::trig
    n1["Zip Entries"]:::act
    n2["Extract Reviews"]:::act
    n3["Reviews to List"]:::act
    n4>"Default Data Loader"]:::ai
    n5>"Recursive Character Text Splitter"]:::ai
    n6>"Embeddings OpenAI"]:::ai
    n7["Set Variables"]:::act
    n8["Get Payload of Points"]:::act
    n9["Clusters To List"]:::act
    n10>"OpenAI Chat Model"]:::ai
    n11["Only Clusters With 3+ points"]:::act
    n12["Set Variables1"]:::act
    n13["Find Reviews"]:::act
    n14["Prep Output For Export"]:::act
    n15["Export To Sheets"]:::act
    n16["Clear Existing Reviews"]:::act
    n17[/"Trigger Insights"/]:::sub
    n18["Prep Values For Trigger"]:::act
    n19(["Execute Workflow Trigger"]):::trig
    n20["Get TrustPilot Page"]:::act
    n21>"Qdrant Vector Store"]:::ai
    n22[["Apply K-means Clustering Algorithm"]]:::code
    n23>"Customer Insights Agent"]:::ai
    n1 --> n3
    n13 --> n22
    n7 --> n16
    n12 --> n13
    n2 --> n1
    n3 --> n21
    n9 --> n11
    n6 -.-> n21
    n10 -.-> n23
    n4 -.-> n21
    n20 --> n2
    n21 --> n18
    n8 --> n23
    n16 --> n20
    n14 --> n15
    n23 --> n14
    n18 --> n17
    n19 --> n12
    n11 --> n8
    n5 -.-> n4
    n0 --> n7
    n22 --> n9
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
- E-04 'Get Payload of Points' carries a credential id from another instance; reselect it after import
- E-05 'Get Payload of Points' has neither retry nor an error path
- E-05 'Get Payload of Points' has no timeout
- E-04 'OpenAI Chat Model' carries a credential id from another instance; reselect it after import
- E-04 'Find Reviews' carries a credential id from another instance; reselect it after import
- E-05 'Find Reviews' has neither retry nor an error path
- E-05 'Find Reviews' has no timeout

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/AI_Research_RAG_and_Data_Analysis/Customer%20Insights%20with%20Qdrant%2C%20Python%20and%20Information%20Extractor.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
