# Send daily translated Calvin and Hobbes Comics to Discord

This workflow automates the daily retrieval of Calvin and Hobbes comics, translates the dialogues into English and Korean (or other languages), and posts them to Discord.

**Function:** Personal productivity / personal and fun  
**Tool:** n8n  
**Trigger:** scheduleTrigger  
**Apps:** Discord  
**AI:** AI nodes, OpenAI  
**Credentials to create:** discordWebhookApi, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Schedule Trigger"]):::trig
    n1>"OpenAI"]:::ai
    n2["param"]:::act
    n3["Discord"]:::act
    n4>"OpenAI Chat Model"]:::ai
    n5>"Information Extractor"]:::ai
    n6["HTTP Request"]:::act
    n2 --> n6
    n1 --> n3
    n6 --> n5
    n0 --> n2
    n4 -.-> n5
    n5 --> n1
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

- E-04 'OpenAI' carries a credential id from another instance; reselect it after import
- E-04 'Discord' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat Model' carries a credential id from another instance; reselect it after import
- E-05 'HTTP Request' has neither retry nor an error path
- E-05 'HTTP Request' has no timeout
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Discord/Send%20daily%20translated%20Calvin%20and%20Hobbes%20Comics%20to%20Discord.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
