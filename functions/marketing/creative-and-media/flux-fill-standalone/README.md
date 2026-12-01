# FLUX-fill standalone

Deliver the editor with links to the images Image processing part Send back edited image Add extra steps to save an edited image Image array Load from PC Select one of the default images Change this node to get image URLs from your data sou

**Function:** Marketing / creative and media  
**Tool:** n8n  
**Trigger:** webhook  
**Apps:** core nodes only  
**AI:** none  
**Credentials to create:** httpHeaderAuth  
**Checked:** lint and import

```mermaid
flowchart LR
    n0["Merge"]:::act
    n1["Respond to Webhook"]:::act
    n2["Wait 3 sec"]:::act
    n3{"Is Ready?"}:::dec
    n4["FLUX Fill"]:::act
    n5["Check FLUX status"]:::act
    n6["Get Fill Image"]:::act
    n7["Show the image to user"]:::act
    n8["Mockups"]:::act
    n9(["Webhook"]):::trig
    n10["Editor page"]:::act
    n11["NO OP"]:::act
    n0 --> n10
    n11 --> n4
    n8 --> n0
    n9 --> n0
    n9 --> n8
    n9 --> n11
    n4 --> n2
    n3 -->|yes| n6
    n3 -->|no| n2
    n2 --> n5
    n10 --> n1
    n6 --> n7
    n5 --> n3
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

- E-04 'FLUX Fill' carries a credential id from another instance; reselect it after import
- E-05 'FLUX Fill' has neither retry nor an error path
- E-05 'FLUX Fill' has no timeout
- E-04 'Check FLUX status' carries a credential id from another instance; reselect it after import
- E-05 'Check FLUX status' has neither retry nor an error path
- E-05 'Check FLUX status' has no timeout
- E-05 'Get Fill Image' has neither retry nor an error path
- E-05 'Get Fill Image' has no timeout

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/%F0%9F%8E%A8%20Interactive%20Image%20Editor%20with%20FLUX.1%20Fill%20Tool%20for%20Inpainting.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
