# Transform Image to Lego Style Using Line and Dall-E

Transform Image to Lego Style Using Line and Dall-E

**Function:** Personal productivity / personal and fun  
**Tool:** n8n  
**Trigger:** webhook  
**Apps:** core nodes only  
**AI:** AI nodes  
**Credentials to create:** openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Receive a Line Webhook"]):::trig
    n1["Receive Line Messages"]:::act
    n2>"Creating an Image using Dall-E"]:::ai
    n3>"Creating a Prompt for Dall-E (Lego Style)"]:::ai
    n4["Send Back an Image through Line"]:::act
    n1 --> n3
    n0 --> n1
    n2 --> n4
    n3 --> n2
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

- E-06 webhook 'Receive a Line Webhook' has no authentication; add header auth or verify a signature in code
- E-05 'Receive Line Messages' has neither retry nor an error path
- E-05 'Receive Line Messages' has no timeout
- E-04 'Creating an Image using Dall-E' carries a credential id from another instance; reselect it after import
- E-04 'Creating a Prompt for Dall-E (Lego Style)' carries a credential id from another instance; reselect it after import
- E-05 'Send Back an Image through Line' has neither retry nor an error path
- E-05 'Send Back an Image through Line' has no timeout

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/Transform%20Image%20to%20Lego%20Style%20Using%20Line%20and%20Dall-E.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
