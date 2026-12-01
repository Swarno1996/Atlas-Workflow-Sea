# Telegram AI Support Bot with Conversation Memory

Turns a Telegram bot into an AI support assistant with per-customer conversation memory and multilingual replies; works with OpenAI or local models via Ollama.

**Function:** Customer success and support / support  
**Tool:** n8n  
**Trigger:** telegramTrigger  
**Apps:** Telegram  
**AI:** AI nodes, OpenAI  
**Credentials to create:** openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Telegram Trigger"]):::trig
    n1>"AI Agent"]:::ai
    n2>"Chat Model"]:::ai
    n3>"Chat Memory"]:::ai
    n4["Send Reply"]:::act
    n0 --> n1
    n1 --> n4
    n2 -.-> n1
    n3 -.-> n1
    classDef trig fill:#efe5cf,stroke:#2a2018,color:#2a2018
    classDef dec fill:#fff8e8,stroke:#9a2a1c,color:#2a2018
    classDef code fill:#e6efe9,stroke:#2f5d50,color:#1d332c
    classDef store fill:#e9e4f2,stroke:#4b3d78,color:#2a2240
    classDef sub fill:#e3edf5,stroke:#2b4f6e,color:#1c3247
    classDef ai fill:#f6e7e1,stroke:#9a2a1c,color:#3d1a12
    classDef act fill:#ffffff,stroke:#6b5f50,color:#2a2018
```

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Telegram/Telegram%20AI%20Support%20Bot%20with%20Conversation%20Memory.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
