# Build Your Own Image Search Using AI Object Detection, CDN and ElasticSearch

Build Your Own Image Search Using AI Object Detection, CDN and ElasticSearch. See the sticky notes in the workflow for setup.

**Function:** AI building blocks / vision and media  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** Elasticsearch  
**AI:** none  
**Credentials to create:** cloudflareApi, elasticsearchApi, httpQueryAuth  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When clicking Test workflow"]):::trig
    n1["Fetch Source Image"]:::act
    n2["Split Out Results Only"]:::act
    n3["Filter Score = 0.9"]:::act
    n4["Crop Object From Image"]:::act
    n5["Set Variables"]:::act
    n6["Use Detr-Resnet-50 Object Classification"]:::act
    n7["Upload to Cloudinary"]:::act
    n8["Create Docs In Elasticsearch"]:::act
    n9["Fetch Source Image Again"]:::act
    n5 --> n1
    n1 --> n6
    n3 --> n9
    n7 --> n8
    n4 --> n7
    n2 --> n3
    n9 --> n4
    n0 --> n5
    n6 --> n2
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

- E-05 'Fetch Source Image' has neither retry nor an error path
- E-05 'Fetch Source Image' has no timeout
- E-04 'Use Detr-Resnet-50 Object Classification' carries a credential id from another instance; reselect it after import
- E-05 'Use Detr-Resnet-50 Object Classification' has neither retry nor an error path
- E-05 'Use Detr-Resnet-50 Object Classification' has no timeout
- E-04 'Upload to Cloudinary' carries a credential id from another instance; reselect it after import
- E-05 'Upload to Cloudinary' has neither retry nor an error path
- E-05 'Upload to Cloudinary' has no timeout

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/AI_Research_RAG_and_Data_Analysis/Build%20Your%20Own%20Image%20Search%20Using%20AI%20Object%20Detection%2C%20CDN%20and%20ElasticSearch.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
