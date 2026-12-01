# Compose reply draft in Gmail with OpenAI Assistant

Generates draft replies in Gmail using OpenAI. Triggers on new emails, extracts content, and creates a suggested reply draft to streamline responses.

**Function:** Personal productivity / email and calendar  
**Tool:** n8n  
**Trigger:** scheduleTrigger  
**Apps:** Gmail  
**AI:** AI nodes  
**Credentials to create:** gmailOAuth2, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0[["Convert raw to base64"]]:::code
    n1["Add email draft to thread"]:::act
    n2["Remove AI label from email"]:::act
    n3(["Schedule trigger (1 min)"]):::trig
    n4["Map fields for further processing"]:::act
    n5["Convert response to HTML"]:::act
    n6["Build email raw"]:::act
    n7["Get threads with specific labels"]:::act
    n8>"Ask OpenAI Assistant"]:::ai
    n9["Loop over threads"]:::act
    n10["Get thread messages"]:::act
    n11["Return last message in thread"]:::act
    n12["Get single message content"]:::act
    n6 --> n0
    n9 --> n12
    n9 --> n10
    n10 --> n11
    n8 --> n4
    n0 --> n1
    n5 --> n6
    n3 --> n7
    n1 --> n2
    n12 --> n8
    n11 --> n9
    n7 --> n9
    n4 --> n5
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

- E-04 'Add email draft to thread' carries a credential id from another instance; reselect it after import
- E-05 'Add email draft to thread' has neither retry nor an error path
- E-05 'Add email draft to thread' has no timeout
- E-04 'Remove AI label from email' carries a credential id from another instance; reselect it after import
- E-04 'Get threads with specific labels' carries a credential id from another instance; reselect it after import
- E-04 'Ask OpenAI Assistant' carries a credential id from another instance; reselect it after import
- E-04 'Get thread messages' carries a credential id from another instance; reselect it after import
- E-04 'Get single message content' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Gmail_and_Email_Automation/Compose%20reply%20draft%20in%20Gmail%20with%20OpenAI%20Assistant.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
