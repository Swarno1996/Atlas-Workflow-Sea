# CV Resume PDF Parsing with Multimodal Vision AI

This workflow converts candidate resume PDFs to images, uses a Vision Language Model to assess candidate fit, and includes logic to bypass hidden AI prompts in resumes.

**Function:** Operations, HR and finance / hr and recruiting  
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
    n2{"Should Proceed To Stage 2?"}:::dec
    n3["Download Resume"]:::act
    n4["PDF-to-Image API"]:::act
    n5["Resize Converted Image"]:::act
    n6>"Google Gemini Chat Model"]:::ai
    n7>"Candidate Resume Analyser"]:::ai
    n3 --> n4
    n4 --> n5
    n5 --> n7
    n6 -.-> n7
    n1 -.-> n7
    n7 --> n2
    n0 --> n3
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

- E-04 'Download Resume' carries a credential id from another instance; reselect it after import
- E-05 'PDF-to-Image API' has neither retry nor an error path
- E-05 'PDF-to-Image API' has no timeout
- E-04 'Google Gemini Chat Model' carries a credential id from another instance; reselect it after import
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/PDF_and_Document_Processing/CV%20Resume%20PDF%20Parsing%20with%20Multimodal%20Vision%20AI.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
