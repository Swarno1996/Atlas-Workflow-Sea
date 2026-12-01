# Extract personal data with a self-hosted LLM Mistral NeMo

Update data source When you change the data source, remember to update the Prompt Source (User Message) setting in the Basic LLM Chain node.

**Function:** Operations, HR and finance / documents  
**Tool:** n8n  
**Trigger:** chatTrigger  
**Apps:** core nodes only  
**AI:** AI nodes, LmChatOllama  
**Credentials to create:** ollamaApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When chat message received"]):::trig
    n1>"Ollama Chat Model"]:::ai
    n2>"Auto-fixing Output Parser"]:::ai
    n3>"Structured Output Parser"]:::ai
    n4>"Basic LLM Chain"]:::ai
    n5["On Error"]:::act
    n6["Extract JSON Output"]:::act
    n4 --> n6
    n4 --> n5
    n1 -.-> n2
    n1 -.-> n4
    n3 -.-> n2
    n2 -.-> n4
    n0 --> n4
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

- E-04 'Ollama Chat Model' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/Extract%20personal%20data%20with%20self-hosted%20LLM%20Mistral%20NeMo.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
