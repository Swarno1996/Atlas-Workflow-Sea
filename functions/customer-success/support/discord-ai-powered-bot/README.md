# Discord AI-powered bot

This workflow creates an AI-powered Discord bot that categorizes user messages (success story, urgent issue, ticket) and routes them to the appropriate department (customer success, IT, customer support).

**Function:** Customer success and support / support  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** Discord, OpenAI  
**AI:** none  
**Credentials to create:** openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When clicking Execute Workflow"]):::trig
    n1(["Webhook"]):::trig
    n2["No Operation, do nothing"]:::act
    n3["Analyze user request"]:::act
    n4{"Select category"}:::dec
    n5["Parse JSON"]:::act
    n6["User Success Dept"]:::act
    n7["IT Dept"]:::act
    n8["Helpdesk"]:::act
    n1 --> n3
    n5 --> n4
    n4 -->|other| n6
    n4 -->|other| n7
    n4 -->|other| n8
    n4 -->|other| n2
    n3 --> n5
    n0 --> n3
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

- E-06 webhook 'Webhook' has no authentication; add header auth or verify a signature in code
- E-04 'Analyze user request' carries a credential id from another instance; reselect it after import
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Discord/Discord%20AI-powered%20bot.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
