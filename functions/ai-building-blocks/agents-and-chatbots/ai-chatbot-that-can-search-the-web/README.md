# AI chatbot that can search the web

The conversation history(last 20 messages) is stored in a buffer memory Tools which agent can use to accomplish the task Conversational agent will utilise available tools to answer the prompt.

**Function:** AI building blocks / agents and chatbots  
**Tool:** n8n  
**Trigger:** manualChatTrigger  
**Apps:** core nodes only  
**AI:** AI nodes, OpenAI  
**Credentials to create:** openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["On new manual Chat Message"]):::trig
    n1>"Chat OpenAI"]:::ai
    n2>"Wikipedia"]:::ai
    n3>"Window Buffer Memory"]:::ai
    n4>"SerpAPI"]:::ai
    n5>"AI Agent"]:::ai
    n4 -.-> n5
    n2 -.-> n5
    n1 -.-> n5
    n3 -.-> n5
    n0 --> n5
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

- E-04 'Chat OpenAI' carries a credential id from another instance; reselect it after import
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/AI%20chatbot%20that%20can%20search%20the%20web.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
