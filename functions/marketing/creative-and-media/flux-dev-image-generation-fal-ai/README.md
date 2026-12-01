# Flux Dev Image Generation Fal.ai

Set Parameter Here set Image Prompt and related settings Set Drive Folder Here Generic Credential Type Header : Authorization Key $FALKEY" for example: Key 6f2960baxxxxxxxxx

**Function:** Marketing / creative and media  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** Google Drive  
**AI:** none  
**Credentials to create:** googleDriveOAuth2Api, httpHeaderAuth  
**Checked:** lint and import

```mermaid
flowchart LR
    n0["Fal Flux"]:::act
    n1["Get Image Result URL"]:::act
    n2["Download Image"]:::act
    n3["Google Drive"]:::act
    n4(["When clicking ‘Test workflow’"]):::trig
    n5["Wait 3 Sec"]:::act
    n6["Check Status"]:::act
    n7{"Completed?"}:::dec
    n8["Edit Fields"]:::act
    n0 --> n5
    n7 -->|yes| n1
    n7 -->|no| n5
    n5 --> n6
    n8 --> n0
    n6 --> n7
    n2 --> n3
    n1 --> n2
    n4 --> n8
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

- E-04 'Fal Flux' carries a credential id from another instance; reselect it after import
- E-05 'Fal Flux' has neither retry nor an error path
- E-05 'Fal Flux' has no timeout
- E-04 'Get Image Result URL' carries a credential id from another instance; reselect it after import
- E-05 'Get Image Result URL' has neither retry nor an error path
- E-05 'Get Image Result URL' has no timeout
- E-05 'Download Image' has neither retry nor an error path
- E-05 'Download Image' has no timeout

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Google_Drive_and_Google_Sheets/Flux%20Dev%20Image%20Generation%20%28Fal.ai%29%20to%20Google%20Drive.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
