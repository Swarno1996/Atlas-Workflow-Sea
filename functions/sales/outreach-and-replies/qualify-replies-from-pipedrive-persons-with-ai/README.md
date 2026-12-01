# Qualify replies from Pipedrive persons with AI

Uses AI to qualify and categorize replies from Pipedrive contacts.

**Function:** Sales / outreach and replies  
**Tool:** n8n  
**Trigger:** gmailTrigger  
**Apps:** Gmail, OpenAI, Pipedrive  
**AI:** none  
**Credentials to create:** gmailOAuth2, openAiApi, pipedriveApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0["Search Person in CRM"]:::act
    n1{"In campaign?"}:::dec
    n2["Get person from CRM"]:::act
    n3["Is interested?"]:::act
    n4["Get email"]:::act
    n5["Create deal in CRM"]:::act
    n6{"IF interested"}:::dec
    n7[["Get response"]]:::code
    n8(["Email box 1"]):::trig
    n9(["Email box 2"]):::trig
    n4 --> n0
    n8 --> n4
    n9 --> n4
    n7 --> n6
    n1 -->|yes| n3
    n6 -->|yes| n5
    n3 --> n7
    n2 --> n1
    n0 --> n2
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

- E-04 'Search Person in CRM' carries a credential id from another instance; reselect it after import
- E-04 'Get person from CRM' carries a credential id from another instance; reselect it after import
- E-04 'Is interested?' carries a credential id from another instance; reselect it after import
- E-04 'Create deal in CRM' carries a credential id from another instance; reselect it after import
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Other_Integrations_and_Use_Cases/Qualify%20replies%20from%20Pipedrive%20persons%20with%20AI.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
