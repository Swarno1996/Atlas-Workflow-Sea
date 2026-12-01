# 🗨️Ollama Chat

🦙 Ollama Chat Workflow A simple N8N workflow that integrates Ollama LLM for chat message processing and returns a structured JSON object.

**Function:** AI building blocks / agents and chatbots  
**Tool:** n8n  
**Trigger:** chatTrigger  
**Apps:** core nodes only  
**AI:** AI nodes  
**Credentials to create:** ollamaApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When chat message received"]):::trig
    n1>"Basic LLM Chain"]:::ai
    n2>"Ollama Model"]:::ai
    n3["Structured Response"]:::act
    n4["Error Response"]:::act
    n5["JSON to Object"]:::act
    n2 -.-> n1
    n5 --> n3
    n1 --> n5
    n1 --> n4
    n0 --> n1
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

- E-04 'Ollama Model' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/%F0%9F%94%90%F0%9F%A6%99%F0%9F%A4%96%20Private%20%26%20Local%20Ollama%20Self-Hosted%20AI%20Assistant.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
