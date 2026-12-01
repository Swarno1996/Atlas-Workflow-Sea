# Transcribing Bank Statements To Markdown Using Gemini Vision AI

Try Me Out! This workflow converts a bank statement to markdown, faithfully capturing the details using the power of Vision Language Models ("VLMs").

**Function:** Operations, HR and finance / finance  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** Compression, Google Drive  
**AI:** AI nodes, Google Gemini  
**Credentials to create:** googleDriveOAuth2Api, googlePalmApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When clicking ‘Test workflow’"]):::trig
    n1>"Google Gemini Chat Model"]:::ai
    n2["Sort Pages"]:::act
    n3["Get Bank Statement"]:::act
    n4["Split PDF into Images"]:::act
    n5["Extract Zip File"]:::act
    n6[["Images To List"]]:::code
    n7["Resize Images For AI"]:::act
    n8>"Google Gemini Chat Model1"]:::ai
    n9["Combine All Pages"]:::act
    n10>"Extract All Deposit Table Rows"]:::ai
    n11>"Transcribe to Markdown"]:::ai
    n2 --> n7
    n6 --> n2
    n5 --> n6
    n9 --> n10
    n3 --> n4
    n7 --> n11
    n4 --> n5
    n11 --> n9
    n1 -.-> n11
    n8 -.-> n10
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

- E-04 'Google Gemini Chat Model' carries a credential id from another instance; reselect it after import
- E-04 'Get Bank Statement' carries a credential id from another instance; reselect it after import
- E-05 'Split PDF into Images' has neither retry nor an error path
- E-05 'Split PDF into Images' has no timeout
- E-04 'Google Gemini Chat Model1' carries a credential id from another instance; reselect it after import
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/PDF_and_Document_Processing/Transcribing%20Bank%20Statements%20To%20Markdown%20Using%20Gemini%20Vision%20AI.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
