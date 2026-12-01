# Summarize the New Documents from Google Drive and Save Summary in Google Sheet

Monitors Google Drive for new documents, summarizes their content using AI, and saves these summaries into a Google Sheet for quick overview and analysis.

**Function:** Personal productivity / messaging and notes  
**Tool:** n8n  
**Trigger:** googleDriveTrigger  
**Apps:** Google Drive, Google Sheets, GoogleDocs  
**AI:** AI nodes  
**Credentials to create:** googleApi, googleSheetsOAuth2Api, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0["Google Docs"]:::act
    n1>"Wikipedia"]:::ai
    n2>"Calculator"]:::ai
    n3["Google Sheets"]:::act
    n4(["Google Drive "]):::trig
    n5>"Generate Summary AI"]:::ai
    n1 -.-> n5
    n2 -.-> n5
    n0 --> n5
    n4 --> n0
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

- E-04 'Google Docs' carries a credential id from another instance; reselect it after import
- E-04 'Google Sheets' carries a credential id from another instance; reselect it after import
- E-04 'Google Drive ' carries a credential id from another instance; reselect it after import
- E-04 'Generate Summary AI' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Google_Drive_and_Google_Sheets/Summarize%20the%20New%20Documents%20from%20Google%20Drive%20and%20Save%20Summary%20in%20Google%20Sheet.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
