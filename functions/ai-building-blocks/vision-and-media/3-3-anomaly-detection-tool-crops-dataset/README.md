# [3/3] Anomaly detection tool (crops dataset)

We are working here with crops dataset: Existing (so not anomalies) crops images in dataset are: - 'pearlmillet(bajra)', - 'tobacco-plant', - 'cherry', - 'cotton', - 'banana', - 'cucumber', - 'maize', - 'wheat', - 'clove', - 'jowar', - 'oli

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
    n1["Get similarity of medoids"]:::act
    n2[["Compare scores"]]:::code
    n3["Variables for medoids"]:::act
    n4["Info About Crop Labeled Clusters"]:::act
    n5["Total Points in Collection"]:::act
    n6["Each Crop Counts"]:::act
    n7["Image URL hardcode"]:::act
    n8(["Execute Workflow Trigger"]):::trig
    n0 --> n1
    n6 --> n4
    n7 --> n3
    n3 --> n5
    n8 --> n7
    n1 --> n2
    n5 --> n6
    n4 --> n0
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
- E-04 'Get similarity of medoids' carries a credential id from another instance; reselect it after import
- E-05 'Get similarity of medoids' has neither retry nor an error path
- E-05 'Get similarity of medoids' has no timeout
- E-04 'Total Points in Collection' carries a credential id from another instance; reselect it after import
- E-05 'Total Points in Collection' has neither retry nor an error path

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/AI_Research_RAG_and_Data_Analysis/Automated%20Hugging%20Face%20Paper%20Summary%20Fetching%20%26%20Categorization%20Workflow.json (also published as 1 near copies)

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
