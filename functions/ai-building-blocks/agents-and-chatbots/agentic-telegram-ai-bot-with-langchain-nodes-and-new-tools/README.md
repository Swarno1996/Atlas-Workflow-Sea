# Agentic Telegram AI bot with LangChain nodes and new tools

An advanced Telegram bot leveraging LangChain and OpenAI for conversational AI. Supports memory, dynamic tool use, and handles incoming events for rich, context-aware chat interactions.

**Function:** AI building blocks / agents and chatbots  
**Tool:** n8n  
**Trigger:** telegramTrigger  
**Apps:** Telegram  
**AI:** AI nodes, OpenAI  
**Credentials to create:** openAiApi, telegramApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0>"OpenAI Chat Model"]:::ai
    n1>"Window Buffer Memory"]:::ai
    n2(["Listen for incoming events"]):::trig
    n3["Send final reply"]:::act
    n4["Send back an image"]:::act
    n5>"Generate image in Dalle"]:::ai
    n6>"AI Agent"]:::ai
    n6 --> n3
    n0 -.-> n6
    n4 -.-> n6
    n1 -.-> n6
    n5 -.-> n6
    n2 --> n6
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
- E-04 'Listen for incoming events' carries a credential id from another instance; reselect it after import
- E-04 'Send final reply' carries a credential id from another instance; reselect it after import
- E-04 'Send back an image' carries a credential id from another instance; reselect it after import
- E-04 'Generate image in Dalle' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Telegram/Agentic%20Telegram%20AI%20bot%20with%20with%20LangChain%20nodes%20and%20new%20tools.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
