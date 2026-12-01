# Creating a AI Slack Bot with Google Gemini

Builds an AI Slack bot using Google Gemini, handling webhooks, integrating an AI agent, managing memory, and responding to Slack messages.

**Function:** AI building blocks / agents and chatbots  
**Tool:** n8n  
**Trigger:** webhook  
**Apps:** Slack  
**AI:** AI nodes, Google Gemini  
**Credentials to create:** slackApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0>"Google Gemini Chat Model"]:::ai
    n1>"Window Buffer Memory"]:::ai
    n2["Send response back to slack channel"]:::act
    n3(["Webhook to receive message"]):::trig
    n4>"Agent"]:::ai
    n4 --> n2
    n1 -.-> n4
    n0 -.-> n4
    n3 --> n4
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

- E-06 webhook 'Webhook to receive message' has no authentication; add header auth or verify a signature in code
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Slack/Creating%20a%20AI%20Slack%20Bot%20with%20Google%20Gemini.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
