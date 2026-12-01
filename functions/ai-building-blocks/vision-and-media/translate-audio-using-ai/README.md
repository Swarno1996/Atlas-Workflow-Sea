# Translate audio using AI

Translate audio using AI. See the sticky notes in the workflow for setup.

**Function:** AI building blocks / vision and media  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** core nodes only  
**AI:** AI nodes, OpenAI  
**Credentials to create:** httpHeaderAuth, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0>"OpenAI Chat Model"]:::ai
    n1(["When clicking Execute Workflow"]):::trig
    n2["Generate French Audio"]:::act
    n3["Set ElevenLabs voice ID and text"]:::act
    n4>"Translate Text to English"]:::ai
    n5["Translate English text to speech"]:::act
    n6["Transcribe Audio"]:::act
    n6 --> n4
    n0 -.-> n4
    n2 --> n6
    n4 --> n5
    n3 --> n2
    n1 --> n3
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
- E-04 'Generate French Audio' carries a credential id from another instance; reselect it after import
- E-05 'Generate French Audio' has neither retry nor an error path
- E-05 'Generate French Audio' has no timeout
- E-04 'Translate English text to speech' carries a credential id from another instance; reselect it after import
- E-05 'Translate English text to speech' has neither retry nor an error path
- E-05 'Translate English text to speech' has no timeout
- E-04 'Transcribe Audio' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/Translate%20audio%20using%20AI.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
