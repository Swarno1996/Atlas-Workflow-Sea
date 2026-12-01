# Remove Personally Identifiable Information (PII) from CSV Files with OpenAI

Remove PII from CSV Files This workflow monitors a Google Drive folder for new CSV files, identifies and removes PII columns using OpenAI, and uploads the sanitized file back to the drive.

**Function:** Revenue operations and data / data and sync  
**Tool:** n8n  
**Trigger:** googleDriveTrigger  
**Apps:** Google Drive  
**AI:** AI nodes  
**Credentials to create:** googleDriveOAuth2Api, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Google Drive Trigger"]):::trig
    n1["Google Drive"]:::act
    n2["Extract from File"]:::act
    n3>"OpenAI"]:::ai
    n4["Merge"]:::act
    n5["Upload to Drive"]:::act
    n6["Get filename"]:::act
    n7["Get result"]:::act
    n8[["Remove PII columns"]]:::code
    n4 --> n8
    n3 --> n7
    n7 --> n4
    n6 --> n4
    n1 --> n2
    n2 --> n3
    n2 --> n4
    n8 --> n5
    n0 --> n6
    n0 --> n1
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

- E-04 'Google Drive Trigger' carries a credential id from another instance; reselect it after import
- E-04 'Google Drive' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI' carries a credential id from another instance; reselect it after import
- E-04 'Upload to Drive' carries a credential id from another instance; reselect it after import
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/PDF_and_Document_Processing/Remove%20Personally%20Identifiable%20Information%20%28PII%29%20from%20CSV%20Files%20with%20OpenAI.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
