# Automate Image Validation Tasks using AI Vision

Automate Image Validation Tasks using AI Vision. See the sticky notes in the workflow for setup.

**Function:** AI building blocks / vision and media  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** Google Drive  
**AI:** AI nodes, Google Gemini  
**Credentials to create:** googleDriveOAuth2Api, googlePalmApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When clicking ‘Test workflow’"]):::trig
    n1>"Structured Output Parser"]:::ai
    n2["Photo URLs"]:::act
    n3["Photos To List"]:::act
    n4["Download Photos"]:::act
    n5["Resize For AI"]:::act
    n6>"Passport Photo Validator"]:::ai
    n7>"Google Gemini Chat Model"]:::ai
    n2 --> n3
    n5 --> n6
    n3 --> n4
    n4 --> n5
    n7 -.-> n6
    n1 -.-> n6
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

- E-04 'Download Photos' carries a credential id from another instance; reselect it after import
- E-04 'Google Gemini Chat Model' carries a credential id from another instance; reselect it after import
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/Automate%20Image%20Validation%20Tasks%20using%20AI%20Vision.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
