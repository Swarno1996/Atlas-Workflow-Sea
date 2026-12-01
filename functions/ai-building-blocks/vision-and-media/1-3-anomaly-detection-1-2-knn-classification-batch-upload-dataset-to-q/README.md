# [1/3 - anomaly detection] [1/2 - KNN classification] Batch upload dataset to Qdrant (crops dataset)

In the next workflow, we're going to use Qdrant to get the number of images belonging to each crop type defined by cropname (for example, "cucumber").

**Function:** AI building blocks / vision and media  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** GoogleCloudStorage  
**AI:** none  
**Credentials to create:** googleCloudStorageOAuth2Api, httpHeaderAuth, qdrantApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When clicking ‘Test workflow’"]):::trig
    n1["Google Cloud Storage"]:::act
    n2["Get fields for Qdrant"]:::act
    n3["Qdrant cluster variables"]:::act
    n4["Embed crop image"]:::act
    n5["Create Qdrant Collection"]:::act
    n6["Check Qdrant Collection Existence"]:::act
    n7["Batches in the API's format"]:::act
    n8["Batch Upload to Qdrant"]:::act
    n9[["Split in batches, generate uuids for Qdrant points"]]:::code
    n10{"If collection exists"}:::dec
    n11["Payload index on crop_name"]:::act
    n12["Filtering out tomato to test anomalies"]:::act
    n4 --> n8
    n1 --> n2
    n10 -->|yes| n1
    n10 -->|no| n5
    n2 --> n12
    n5 --> n11
    n3 --> n6
    n11 --> n1
    n7 --> n4
    n6 --> n10
    n0 --> n3
    n12 --> n9
    n9 --> n7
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

- E-04 'Google Cloud Storage' carries a credential id from another instance; reselect it after import
- E-04 'Embed crop image' carries a credential id from another instance; reselect it after import
- E-05 'Embed crop image' has neither retry nor an error path
- E-05 'Embed crop image' has no timeout
- E-04 'Create Qdrant Collection' carries a credential id from another instance; reselect it after import
- E-05 'Create Qdrant Collection' has neither retry nor an error path
- E-05 'Create Qdrant Collection' has no timeout
- E-04 'Check Qdrant Collection Existence' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/AI_Research_RAG_and_Data_Analysis/Vector%20Database%20as%20a%20Big%20Data%20Analysis%20Tool%20for%20AI%20Agents%20%5B1_3%20anomaly%5D%5B1_2%20KNN%5D.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
