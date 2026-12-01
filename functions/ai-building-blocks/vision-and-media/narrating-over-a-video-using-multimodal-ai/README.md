# Narrating over a Video using Multimodal AI

Try It Out! This n8n template takes a video and extracts frames from it which are used with a multimodal LLM to generate a script.

**Function:** AI building blocks / vision and media  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** Google Drive  
**AI:** AI nodes, OpenAI  
**Credentials to create:** googleDriveOAuth2Api, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0>"OpenAI Chat Model"]:::ai
    n1[["Capture Frames"]]:::code
    n2["Split Out Frames"]:::act
    n3["Download Video"]:::act
    n4["Convert to Binary"]:::act
    n5(["When clicking ‘Test workflow’"]):::trig
    n6["Combine Script"]:::act
    n7["Upload to GDrive"]:::act
    n8["Stay Within Service Limits"]:::act
    n9["For Every 15 Frames"]:::act
    n10["Resize Frame"]:::act
    n11["Aggregate Frames"]:::act
    n12>"Use Text-to-Speech"]:::ai
    n13>"Generate Narration Script"]:::ai
    n10 --> n11
    n1 --> n2
    n6 --> n12
    n3 --> n1
    n11 --> n13
    n2 --> n9
    n4 --> n10
    n0 -.-> n13
    n12 --> n7
    n9 --> n6
    n9 --> n4
    n13 --> n8
    n8 --> n9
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

- E-04 'OpenAI Chat Model' carries a credential id from another instance; reselect it after import
- E-05 'Download Video' has neither retry nor an error path
- E-05 'Download Video' has no timeout
- E-04 'Upload to GDrive' carries a credential id from another instance; reselect it after import
- E-04 'Use Text-to-Speech' carries a credential id from another instance; reselect it after import
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/Narrating%20over%20a%20Video%20using%20Multimodal%20AI.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
