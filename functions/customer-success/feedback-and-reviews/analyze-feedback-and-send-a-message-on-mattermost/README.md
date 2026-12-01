# Analyze feedback and send a message on Mattermost

Analyzes user feedback and sends notifications to Mattermost channels.

**Function:** Customer success and support / feedback and reviews  
**Tool:** n8n  
**Trigger:** typeformTrigger  
**Apps:** GoogleCloudNaturalLanguage, Mattermost, Typeform  
**AI:** none  
**Credentials to create:** googleCloudNaturalLanguageOAuth2Api, mattermostApi, typeformApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Typeform Trigger"]):::trig
    n1["Google Cloud Natural Language"]:::act
    n2{"IF"}:::dec
    n3["Mattermost"]:::act
    n4["NoOp"]:::act
    n2 -->|yes| n3
    n2 -->|no| n4
    n0 --> n1
    n1 --> n2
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

- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Other_Integrations_and_Use_Cases/Analyze%20feedback%20and%20send%20a%20message%20on%20Mattermost.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
