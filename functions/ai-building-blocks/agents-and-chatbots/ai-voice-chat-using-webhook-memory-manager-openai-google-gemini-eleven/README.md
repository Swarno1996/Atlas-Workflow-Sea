# AI Voice Chat using Webhook, Memory Manager, OpenAI, Google Gemini & ElevenLabs

Get Context Save Context For the Text-to-Speech part, we'll use ElevenLabs.io, which is free and offers a variety of voices to choose from.

**Function:** AI building blocks / agents and chatbots  
**Tool:** n8n  
**Trigger:** webhook  
**Apps:** core nodes only  
**AI:** AI nodes, Google Gemini  
**Credentials to create:** googlePalmApi, httpCustomAuth, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0>"Get Chat"]:::ai
    n1>"Insert Chat"]:::ai
    n2["Aggregate"]:::act
    n3>"Window Buffer Memory"]:::ai
    n4>"Google Gemini Chat Model"]:::ai
    n5["Respond to Webhook"]:::act
    n6["ElevenLabs - Generate Audio"]:::act
    n7["Limit"]:::act
    n8>"Basic LLM Chain"]:::ai
    n9(["Webhook"]):::trig
    n10>"OpenAI - Speech to Text"]:::ai
    n7 --> n6
    n9 --> n10
    n0 --> n2
    n2 --> n8
    n1 --> n7
    n8 --> n1
    n3 -.-> n1
    n3 -.-> n0
    n10 --> n0
    n4 -.-> n8
    n6 --> n5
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

- E-04 'Google Gemini Chat Model' carries a credential id from another instance; reselect it after import
- E-04 'ElevenLabs - Generate Audio' carries a credential id from another instance; reselect it after import
- E-05 'ElevenLabs - Generate Audio' has neither retry nor an error path
- E-05 'ElevenLabs - Generate Audio' has no timeout
- E-06 webhook 'Webhook' has no authentication; add header auth or verify a signature in code
- E-04 'OpenAI - Speech to Text' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/AI%20Voice%20Chat%20using%20Webhook%2C%20Memory%20Manager%2C%20OpenAI%2C%20Google%20Gemini%20%26%20ElevenLabs.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
