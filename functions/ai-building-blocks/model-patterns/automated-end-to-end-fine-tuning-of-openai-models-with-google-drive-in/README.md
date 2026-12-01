# Automated End-to-End Fine-Tuning of OpenAI Models with Google Drive Integration

Automates the fine-tuning of OpenAI models by integrating with Google Drive for data input and output, streamlining custom AI model training.

**Function:** AI building blocks / model patterns  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** Google Drive  
**AI:** AI nodes, OpenAI  
**Credentials to create:** googleDriveOAuth2Api, httpHeaderAuth, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When clicking ‘Test workflow’"]):::trig
    n1["Google Drive"]:::act
    n2>"AI Agent"]:::ai
    n3(["When chat message received"]):::trig
    n4>"OpenAI Chat Model"]:::ai
    n5>"Upload File"]:::ai
    n6["Create Fine-tuning Job"]:::act
    n5 --> n6
    n1 --> n5
    n4 -.-> n2
    n3 --> n2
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
- E-04 'OpenAI Chat Model' carries a credential id from another instance; reselect it after import
- E-04 'Upload File' carries a credential id from another instance; reselect it after import
- E-04 'Create Fine-tuning Job' carries a credential id from another instance; reselect it after import
- E-05 'Create Fine-tuning Job' has neither retry nor an error path
- E-05 'Create Fine-tuning Job' has no timeout

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Google_Drive_and_Google_Sheets/Automated%20End-to-End%20Fine-Tuning%20of%20OpenAI%20Models%20with%20Google%20Drive%20Integration.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
