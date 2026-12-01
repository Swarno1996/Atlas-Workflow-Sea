# Whisper Transkription copy

Whisper Transkription copy. See the sticky notes in the workflow for setup.

**Function:** AI building blocks / vision and media  
**Tool:** n8n  
**Trigger:** googleDriveTrigger  
**Apps:** Google Drive, Notion  
**AI:** AI nodes  
**Credentials to create:** googleDriveOAuth2Api, notionApi, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Google Drive Trigger"]):::trig
    n1["Google Drive"]:::act
    n2["Notion"]:::act
    n3>"OpenAI"]:::ai
    n4>"OpenAI1"]:::ai
    n3 --> n4
    n4 --> n2
    n1 --> n3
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
- E-04 'Notion' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI1' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/PDF_and_Document_Processing/Transcribe%20Audio%20Files%2C%20Summarize%20with%20GPT-4%2C%20and%20Store%20in%20Notion.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
