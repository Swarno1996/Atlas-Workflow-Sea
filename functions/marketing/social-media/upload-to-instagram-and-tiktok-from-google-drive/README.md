# Upload to Instagram and Tiktok from Google Drive

Automates uploading media from Google Drive directly to Instagram and TikTok, streamlining social media content publishing.

**Function:** Marketing / social media  
**Tool:** n8n  
**Trigger:** googleDriveTrigger  
**Apps:** Google Drive, Telegram  
**AI:** AI nodes  
**Credentials to create:** googleDriveOAuth2Api, httpHeaderAuth, openAiApi, telegramApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Google Drive Trigger"]):::trig
    n1["Google Drive"]:::act
    n2(["Error Trigger"]):::trig
    n3["Telegram"]:::act
    n4{"If"}:::dec
    n5>"Get Audio from Video"]:::ai
    n6["Read video from Google Drive"]:::act
    n7>"Generate Description for Videos in Tiktok and Instagram"]:::ai
    n8["Read Video from Google Drive"]:::act
    n9["Read Video from Google Drive2"]:::act
    n10["Upload Video and Description to Tiktok"]:::act
    n11["Upload Video and Description to Instagram"]:::act
    n4 -->|yes| n3
    n1 --> n6
    n2 --> n4
    n5 --> n7
    n0 --> n1
    n8 --> n10
    n6 --> n5
    n9 --> n11
    n7 --> n8
    n7 --> n9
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
- E-04 'Telegram' carries a credential id from another instance; reselect it after import
- E-04 'Get Audio from Video' carries a credential id from another instance; reselect it after import
- E-04 'Generate Description for Videos in Tiktok and Instagram' carries a credential id from another instance; reselect it after import
- E-04 'Upload Video and Description to Tiktok' carries a credential id from another instance; reselect it after import
- E-05 'Upload Video and Description to Tiktok' has neither retry nor an error path
- E-05 'Upload Video and Description to Tiktok' has no timeout

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Google_Drive_and_Google_Sheets/Upload%20to%20Instagram%20and%20Tiktok%20from%20Google%20Drive.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
