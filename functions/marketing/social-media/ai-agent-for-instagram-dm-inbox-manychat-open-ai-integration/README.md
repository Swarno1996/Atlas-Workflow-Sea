# AI agent for Instagram DM_inbox. Manychat + Open AI integration

Integrates Manychat with OpenAI to create an AI agent for managing Instagram direct messages.

**Function:** Marketing / social media  
**Tool:** n8n  
**Trigger:** webhook  
**Apps:** core nodes only  
**AI:** AI nodes, OpenAI  
**Credentials to create:** openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0["Set your system promt for AI"]:::act
    n1>"Local n8n memory"]:::ai
    n2>"ChatGPT model"]:::ai
    n3["Send respond "]:::act
    n4(["Getting message from Instagram"]):::trig
    n5>"AI Agent"]:::ai
    n5 --> n3
    n2 -.-> n5
    n1 -.-> n5
    n0 --> n5
    n4 --> n0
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

- E-04 'ChatGPT model' carries a credential id from another instance; reselect it after import
- E-06 webhook 'Getting message from Instagram' has no authentication; add header auth or verify a signature in code

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Instagram_Twitter_Social_Media/AI%20agent%20for%20Instagram%20DM_inbox.%20Manychat%20%2B%20Open%20AI%20integration.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
