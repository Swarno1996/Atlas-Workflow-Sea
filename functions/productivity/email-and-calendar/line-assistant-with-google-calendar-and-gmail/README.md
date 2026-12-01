# LINE Assistant with Google Calendar and Gmail

Creates a LINE assistant that integrates with Google Calendar and Gmail.

**Function:** Personal productivity / email and calendar  
**Tool:** n8n  
**Trigger:** webhook  
**Apps:** Gmail, Google Calendar  
**AI:** AI nodes, OpenAI  
**Credentials to create:** gmailOAuth2, googleCalendarOAuth2Api, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0>"AI Agent"]:::ai
    n1>"Window Buffer Memory"]:::ai
    n2>"OpenAI Chat Model"]:::ai
    n3>"Wikipedia"]:::ai
    n4>"OpenAI"]:::ai
    n5{"Switch Between Text and Others"}:::dec
    n6(["Line Receiving"]):::trig
    n7{"Error Handling from AI Response"}:::dec
    n8["Text Cleansing"]:::act
    n9["Line Answering (Error Case)"]:::act
    n10["Line Answering (Ordinary Case)"]:::act
    n11["Google Calendar Create"]:::act
    n12["Google Calendar Read"]:::act
    n13["Gmail Read"]:::act
    n4 --> n7
    n0 --> n4
    n3 -.-> n0
    n13 -.-> n0
    n6 --> n5
    n8 --> n10
    n2 -.-> n0
    n12 -.-> n0
    n1 -.-> n0
    n11 -.-> n0
    n5 --> n0
    n5 -->|other| n9
    n7 --> n8
    n7 -->|other| n9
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

- E-06 webhook 'Line Receiving' has no authentication; add header auth or verify a signature in code
- E-05 'Line Answering (Error Case)' has neither retry nor an error path
- E-05 'Line Answering (Error Case)' has no timeout
- E-05 'Line Answering (Ordinary Case)' has neither retry nor an error path
- E-05 'Line Answering (Ordinary Case)' has no timeout
- E-04 'Google Calendar Create' carries a credential id from another instance; reselect it after import
- E-04 'Google Calendar Read' carries a credential id from another instance; reselect it after import
- E-04 'Gmail Read' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Other_Integrations_and_Use_Cases/LINE%20Assistant%20with%20Google%20Calendar%20and%20Gmail%20Integration.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
