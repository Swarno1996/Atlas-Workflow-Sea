# [2/3] Set up medoids (2 types) for anomaly detection (crops dataset)

Setting Up Medoids for Anomaly Detection Preparatory workflow to set cluster centres and cluster threshold scores, so anomalies can be detected based on these thresholds Here, we're using two approaches to set up these centres: the upper br

**Function:** AI building blocks / vision and media  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** core nodes only  
**AI:** none  
**Credentials to create:** httpHeaderAuth, qdrantApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When clicking ‘Test workflow’"]):::trig
    n1["Total Points in Collection"]:::act
    n2["Cluster Distance Matrix"]:::act
    n3[["Scipy Sparse Matrix"]]:::code
    n4["Set medoid id"]:::act
    n5["Get Medoid Vector"]:::act
    n6["Prepare for Searching Threshold"]:::act
    n7["Searching Score"]:::act
    n8["Threshold Score"]:::act
    n9["Set medoid threshold score"]:::act
    n10["Split Out1"]:::act
    n11["Merge"]:::act
    n12["Textual (visual) crop descriptions"]:::act
    n13["Embed text"]:::act
    n14["Get Medoid by Text"]:::act
    n15["Set text medoid id"]:::act
    n16["Prepare for Searching Threshold1"]:::act
    n17["Threshold Score1"]:::act
    n18["Searching Text Medoid Score"]:::act
    n19["Medoids Variables"]:::act
    n20["Text Medoids Variables"]:::act
    n21["Qdrant cluster variables"]:::act
    n22["Info About Crop Clusters"]:::act
    n23["Crop Counts"]:::act
    n24["Split Out"]:::act
    n25["Set text medoid threshold score"]:::act
    n11 --> n13
    n24 --> n2
    n24 --> n11
    n13 --> n14
    n10 --> n11
    n23 --> n22
    n7 --> n8
    n8 --> n9
    n17 --> n25
    n5 --> n6
    n19 --> n1
    n14 --> n15
    n14 --> n16
    n3 --> n4
    n3 --> n5
    n20 --> n12
    n2 --> n3
    n22 --> n24
    n21 --> n19
    n21 --> n20
    n1 --> n23
    n18 --> n17
    n6 --> n7
    n16 --> n18
    n0 --> n21
    n12 --> n10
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

- E-04 'Total Points in Collection' carries a credential id from another instance; reselect it after import
- E-05 'Total Points in Collection' has neither retry nor an error path
- E-05 'Total Points in Collection' has no timeout
- E-04 'Cluster Distance Matrix' carries a credential id from another instance; reselect it after import
- E-05 'Cluster Distance Matrix' has neither retry nor an error path
- E-05 'Cluster Distance Matrix' has no timeout
- E-04 'Set medoid id' carries a credential id from another instance; reselect it after import
- E-05 'Set medoid id' has neither retry nor an error path

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/AI_Research_RAG_and_Data_Analysis/Vector%20Database%20as%20a%20Big%20Data%20Analysis%20Tool%20for%20AI%20Agents%20%5B2_3%20-%20anomaly%5D.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
