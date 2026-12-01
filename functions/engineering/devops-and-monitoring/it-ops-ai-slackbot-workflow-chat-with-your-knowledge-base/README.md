# IT Ops AI SlackBot Workflow - Chat with your knowledge base

Creates an AI Slackbot for IT Operations, enabling users to chat with a knowledge base to retrieve information and get answers directly within Slack.

**Function:** Engineering, IT and security / devops and monitoring  
**Tool:** n8n  
**Trigger:** webhook  
**Apps:** Slack  
**AI:** AI nodes, OpenAI  
**Credentials to create:** openAiApi, slackApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0["Verify Webhook"]:::act
    n1>"OpenAI Chat Model"]:::ai
    n2["No Operation, do nothing"]:::act
    n3>"Window Buffer Memory"]:::ai
    n4{"Check if Bot"}:::dec
    n5["Send Initial Message"]:::act
    n6["Delete Initial Message"]:::act
    n7["Send Message"]:::act
    n8(["Receive DMs"]):::trig
    n9>"Call Confluence Workflow Tool"]:::ai
    n10>"AI Agent"]:::ai
    n10 --> n6
    n8 --> n0
    n4 -->|yes| n2
    n4 -->|no| n5
    n0 --> n4
    n1 -.-> n10
    n5 --> n10
    n3 -.-> n10
    n6 --> n7
    n9 -.-> n10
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

- E-04 'OpenAI Chat Model' carries a credential id from another instance; reselect it after import
- E-04 'Send Initial Message' carries a credential id from another instance; reselect it after import
- E-04 'Delete Initial Message' carries a credential id from another instance; reselect it after import
- E-04 'Send Message' carries a credential id from another instance; reselect it after import
- E-06 webhook 'Receive DMs' has no authentication; add header auth or verify a signature in code
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Slack/IT%20Ops%20AI%20SlackBot%20Workflow%20-%20Chat%20with%20your%20knowledge%20base.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
