# Generate Text-to-Speech Using Elevenlabs via API

Generate Text-to-Speech Using Elevenlabs via API This workflow provides an API endpoint to generate speech from text using Elevenlabs.io, a popular text-to-speech service.

**Function:** AI building blocks / vision and media  
**Tool:** n8n  
**Trigger:** webhook  
**Apps:** core nodes only  
**AI:** none  
**Credentials to create:** httpCustomAuth  
**Checked:** lint and import

```mermaid
flowchart LR
    n0{"If params correct"}:::dec
    n1["Respond to Webhook"]:::act
    n2(["Webhook"]):::trig
    n3["Generate voice"]:::act
    n4["Error"]:::act
    n2 --> n0
    n3 --> n1
    n0 -->|yes| n3
    n0 -->|no| n4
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
- E-04 'Generate voice' carries a credential id from another instance; reselect it after import
- E-05 'Generate voice' has neither retry nor an error path
- E-05 'Generate voice' has no timeout
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/Generate%20Text-to-Speech%20Using%20Elevenlabs%20via%20API.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
