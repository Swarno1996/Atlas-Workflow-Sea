# [2/2] KNN classifier (lands dataset)

Here we're classifying existing types of satellite imagery of land types: - 'agricultural', - 'airplane', - 'baseballdiamond', - 'beach', - 'buildings', - 'chaparral', - 'denseresidential', - 'forest', - 'freeway', - 'golfcourse', - 'harbor

**Function:** AI building blocks / vision and media  
**Tool:** n8n  
**Trigger:** executeWorkflowTrigger  
**Apps:** core nodes only  
**AI:** none  
**Credentials to create:** httpHeaderAuth, qdrantApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0["Embed image"]:::act
    n1["Query Qdrant"]:::act
    n2[["Majority Vote"]]:::code
    n3["Increase limitKNN"]:::act
    n4["Propagate loop variables"]:::act
    n5["Image Test URL"]:::act
    n6["Return class"]:::act
    n7{"Check tie"}:::dec
    n8["Qdrant variables + embedding + KNN neigbours"]:::act
    n9(["Execute Workflow Trigger"]):::trig
    n7 -->|yes| n3
    n7 -->|no| n6
    n0 --> n8
    n1 --> n4
    n2 --> n7
    n5 --> n0
    n3 --> n1
    n9 --> n5
    n4 --> n2
    n8 --> n1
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

- E-04 'Embed image' carries a credential id from another instance; reselect it after import
- E-05 'Embed image' has neither retry nor an error path
- E-05 'Embed image' has no timeout
- E-04 'Query Qdrant' carries a credential id from another instance; reselect it after import
- E-05 'Query Qdrant' has neither retry nor an error path
- E-05 'Query Qdrant' has no timeout

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/AI_Research_RAG_and_Data_Analysis/Vector%20Database%20as%20a%20Big%20Data%20Analysis%20Tool%20for%20AI%20Agents%20%5B2_2%20KNN%5D.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
