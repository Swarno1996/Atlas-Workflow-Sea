# Prompt-based Object Detection with Gemini 2.0

Fig 1. Output of Object Detection ! 1. Download Test Image Read more about the HTTP node Any compatible image will do (see docs) but best if it isn't too busy or the subjects too obscure.

**Function:** AI building blocks / vision and media  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** core nodes only  
**AI:** none  
**Credentials to create:** googlePalmApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When clicking ‘Test workflow’"]):::trig
    n1["Get Variables"]:::act
    n2["Get Test Image"]:::act
    n3["Gemini 2.0 Object Detection"]:::act
    n4[["Scale Normalised Coords"]]:::code
    n5["Draw Bounding Boxes"]:::act
    n6["Get Image Info"]:::act
    n1 --> n4
    n6 --> n3
    n2 --> n6
    n4 --> n5
    n3 --> n1
    n0 --> n2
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

- E-05 'Get Test Image' has neither retry nor an error path
- E-05 'Get Test Image' has no timeout
- E-04 'Gemini 2.0 Object Detection' carries a credential id from another instance; reselect it after import
- E-05 'Gemini 2.0 Object Detection' has neither retry nor an error path
- E-05 'Gemini 2.0 Object Detection' has no timeout
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/Prompt-based%20Object%20Detection%20with%20Gemini%202.0.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
