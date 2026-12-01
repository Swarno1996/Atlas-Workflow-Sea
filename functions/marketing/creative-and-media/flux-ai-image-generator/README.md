# Flux AI Image Generator

Set style prompt Each Edit fields node after the Switch sets stylePrompt, used in huggingface node.

**Function:** Marketing / creative and media  
**Tool:** n8n  
**Trigger:** formTrigger  
**Apps:** S3  
**AI:** none  
**Credentials to create:** httpHeaderAuth, s3  
**Checked:** lint and import

```mermaid
flowchart LR
    n0["Vivid Pop Explosion"]:::act
    n1["AI Dystopia"]:::act
    n2["Post-Analog Glitchscape"]:::act
    n3["Neon Fauvism"]:::act
    n4["None"]:::act
    n5["Serve webpage"]:::act
    n6["Respond with error"]:::act
    n7["Upload image to S3"]:::act
    n8["Hyper-Surreal Escape"]:::act
    n9(["n8n Form Trigger"]):::trig
    n10["Call hugginface inference api"]:::act
    n11{"Route by style"}:::dec
    n4 --> n10
    n1 --> n10
    n3 --> n10
    n11 -->|Hyper-Surreal Escape| n8
    n11 -->|Post-Analog Glitchscape| n2
    n11 -->|AI Dystopia| n1
    n11 -->|Neon Fauvism| n3
    n11 -->|Vivid Pop Explosion| n0
    n11 -->|other| n4
    n9 --> n11
    n7 --> n5
    n7 --> n6
    n0 --> n10
    n8 --> n10
    n2 --> n10
    n10 --> n7
    n10 --> n6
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

- E-04 'Upload image to S3' carries a credential id from another instance; reselect it after import
- E-04 'Call hugginface inference api' carries a credential id from another instance; reselect it after import
- E-05 'Call hugginface inference api' has no timeout
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/Flux%20AI%20Image%20Generator.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
