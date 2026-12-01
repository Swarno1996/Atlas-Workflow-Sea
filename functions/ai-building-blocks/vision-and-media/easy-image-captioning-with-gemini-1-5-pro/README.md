# Easy Image Captioning with Gemini 1.5 Pro

Try it out! This workflow takes an image and generates a caption for it using AI.

**Function:** AI building blocks / vision and media  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** core nodes only  
**AI:** AI nodes, Google Gemini  
**Credentials to create:** googlePalmApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When clicking ‘Test workflow’"]):::trig
    n1>"Google Gemini Chat Model"]:::ai
    n2>"Structured Output Parser"]:::ai
    n3["Get Info"]:::act
    n4["Resize For AI"]:::act
    n5[["Calculate Positioning"]]:::code
    n6["Apply Caption to Image"]:::act
    n7["Merge Image & Caption"]:::act
    n8["Merge Caption & Positions"]:::act
    n9["Get Image"]:::act
    n10>"Image Captioning Agent"]:::ai
    n3 --> n7
    n9 --> n4
    n9 --> n3
    n4 --> n10
    n5 --> n8
    n7 --> n5
    n7 --> n8
    n10 --> n7
    n1 -.-> n10
    n2 -.-> n10
    n8 --> n6
    n0 --> n9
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

- E-04 'Google Gemini Chat Model' carries a credential id from another instance; reselect it after import
- E-05 'Get Image' has neither retry nor an error path
- E-05 'Get Image' has no timeout
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/Easy%20Image%20Captioning%20with%20Gemini%201.5%20Pro.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
