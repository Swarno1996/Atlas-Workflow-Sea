# Automatic Background Removal for Images in Google Drive

Automatically removes backgrounds from images stored in Google Drive, preparing them for various uses like product catalogs or marketing materials.

**Function:** Marketing / creative and media  
**Tool:** n8n  
**Trigger:** googleDriveTrigger  
**Apps:** Google Drive  
**AI:** none  
**Credentials to create:** googleDriveOAuth2Api  
**Checked:** lint and import

```mermaid
flowchart LR
    n0["Config"]:::act
    n1["remove background"]:::act
    n2["Split Out"]:::act
    n3["Upload Picture to Google Drive"]:::act
    n4["remove background fixed size"]:::act
    n5["Merge"]:::act
    n6["Upload Picture to Google Drive1"]:::act
    n7["Download Image"]:::act
    n8["Get Image Size"]:::act
    n9(["Watch for new images"]):::trig
    n10{"check which output size method is used"}:::dec
    n11["loop all over your images"]:::act
    n5 --> n11
    n0 --> n5
    n2 --> n5
    n7 --> n8
    n8 --> n2
    n1 --> n6
    n9 --> n7
    n9 --> n0
    n11 --> n10
    n4 --> n3
    n3 --> n11
    n6 --> n11
    n10 -->|yes| n4
    n10 -->|no| n1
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

- E-05 'remove background' has neither retry nor an error path
- E-05 'remove background' has no timeout
- E-04 'Upload Picture to Google Drive' carries a credential id from another instance; reselect it after import
- E-05 'remove background fixed size' has neither retry nor an error path
- E-05 'remove background fixed size' has no timeout
- E-04 'Upload Picture to Google Drive1' carries a credential id from another instance; reselect it after import
- E-04 'Download Image' carries a credential id from another instance; reselect it after import
- E-04 'Watch for new images' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Google_Drive_and_Google_Sheets/Automatic%20Background%20Removal%20for%20Images%20in%20Google%20Drive.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
