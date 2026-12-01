# Slack slash commands AI Chat Bot

Implements an AI chatbot accessible via Slack slash commands, processing user commands, interacting with an AI model, and responding within Slack.

**Function:** AI building blocks / agents and chatbots  
**Tool:** n8n  
**Trigger:** webhook  
**Apps:** Slack  
**AI:** AI nodes, OpenAI  
**Credentials to create:** openAiApi, slackApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Webhook"]):::trig
    n1{"Switch"}:::dec
    n2>"Basic LLM Chain"]:::ai
    n3>"OpenAI Chat Model"]:::ai
    n4["Send a Message"]:::act
    n1 -->|ask| n2
    n0 --> n1
    n2 --> n4
    n3 -.-> n2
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

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Slack/Slack%20slash%20commands%20AI%20Chat%20Bot.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
