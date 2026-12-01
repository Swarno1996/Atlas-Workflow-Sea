# Extract text from PDF and image using Vertex AI (Gemini) into CSV

This workflow extracts text from PDFs and images using Vertex AI (Gemini), routes based on file type, and converts the extracted data into a CSV format.

**Function:** Operations, HR and finance / documents  
**Tool:** n8n  
**Trigger:** googleDriveTrigger  
**Apps:** Google Drive  
**AI:** AI nodes, Google Gemini  
**Credentials to create:** googleApi, googlePalmApi, httpHeaderAuth  
**Checked:** lint and import

```mermaid
flowchart LR
    n0>"Google Gemini Chat Model"]:::ai
    n1(["Get PDF or Images"]):::trig
    n2{"Route based on PDF or Image"}:::dec
    n3["Download PDF"]:::act
    n4["Download Image"]:::act
    n5["Extract data from PDF"]:::act
    n6["Send data to A.I."]:::act
    n7["Convert to CSV"]:::act
    n8["Upload to Google Drive"]:::act
    n9["Convert to CSV2"]:::act
    n10["Upload to Google Drive1"]:::act
    n11>"Vertex A.I. extract text"]:::ai
    n3 --> n5
    n7 --> n8
    n4 --> n11
    n9 --> n10
    n1 --> n2
    n6 --> n7
    n5 --> n6
    n0 -.-> n11
    n11 --> n9
    n2 -->|other| n3
    n2 -->|other| n4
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
- E-04 'Get PDF or Images' carries a credential id from another instance; reselect it after import
- E-04 'Download PDF' carries a credential id from another instance; reselect it after import
- E-04 'Download Image' carries a credential id from another instance; reselect it after import
- E-04 'Send data to A.I.' carries a credential id from another instance; reselect it after import
- E-05 'Send data to A.I.' has neither retry nor an error path
- E-05 'Send data to A.I.' has no timeout
- E-04 'Upload to Google Drive' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/PDF_and_Document_Processing/Extract%20text%20from%20PDF%20and%20image%20using%20Vertex%20AI%20%28Gemini%29%20into%20CSV.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
