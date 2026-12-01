# Build an OpenAI Assistant with Google Drive Integration

Demonstrates building an OpenAI Assistant that accesses and utilizes files in Google Drive, enabling it to answer questions or perform tasks based on document content.

**Function:** AI building blocks / rag and knowledge  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** Google Drive  
**AI:** AI nodes  
**Credentials to create:** googleDriveOAuth2Api, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When clicking ‘Test workflow’"]):::trig
    n1["Google Drive"]:::act
    n2(["When chat message received"]):::trig
    n3>"Window Buffer Memory"]:::ai
    n4>"OpenAI"]:::ai
    n5>"OpenAI2"]:::ai
    n6>"OpenAI1"]:::ai
    n7>"OpenAI Assistent"]:::ai
    n5 --> n6
    n1 --> n5
    n3 -.-> n7
    n2 --> n7
    n0 --> n4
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

- E-04 'Google Drive' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI2' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI1' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Assistent' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Google_Drive_and_Google_Sheets/Build%20an%20OpenAI%20Assistant%20with%20Google%20Drive%20Integration.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
