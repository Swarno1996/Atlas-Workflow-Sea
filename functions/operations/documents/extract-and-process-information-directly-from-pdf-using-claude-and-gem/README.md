# Extract and process information directly from PDF using Claude and Gemini

This workflow extracts and processes information directly from PDFs using advanced AI models like Claude and Gemini, enabling intelligent document analysis.

**Function:** Operations, HR and finance / documents  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** Google Drive  
**AI:** none  
**Credentials to create:** anthropicApi, googleDriveOAuth2Api, googlePalmApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When clicking 'Test workflow'"]):::trig
    n1["Extract from File"]:::act
    n2["Google Drive"]:::act
    n3["Call Gemini 2.0 Flash with PDF Capabilities"]:::act
    n4["Call Claude 3.5 Sonnet with PDF Capabilities"]:::act
    n5["Define Prompt"]:::act
    n2 --> n1
    n5 --> n2
    n1 --> n4
    n1 --> n3
    n0 --> n5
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

- E-04 'Google Drive' carries a credential id from another instance; reselect it after import
- E-04 'Call Gemini 2.0 Flash with PDF Capabilities' carries a credential id from another instance; reselect it after import
- E-04 'Call Gemini 2.0 Flash with PDF Capabilities' carries a credential id from another instance; reselect it after import
- E-05 'Call Gemini 2.0 Flash with PDF Capabilities' has neither retry nor an error path
- E-05 'Call Gemini 2.0 Flash with PDF Capabilities' has no timeout
- E-04 'Call Claude 3.5 Sonnet with PDF Capabilities' carries a credential id from another instance; reselect it after import
- E-05 'Call Claude 3.5 Sonnet with PDF Capabilities' has neither retry nor an error path
- E-05 'Call Claude 3.5 Sonnet with PDF Capabilities' has no timeout

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/PDF_and_Document_Processing/Extract%20and%20process%20information%20directly%20from%20PDF%20using%20Claude%20and%20Gemini.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
