# Generate a Song via Webhook (Tunova / Suno API)

POST a prompt to a webhook and get back a finished Suno AI music track (audio URL) — a drop-in music-generation endpoint for your app. Core HTTP node; free API key at tunova.ai.

**Function:** Marketing / creative and media  
**Tool:** n8n  
**Trigger:** webhook  
**Apps:** core nodes only  
**AI:** none  
**Credentials to create:** httpHeaderAuth  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["POST /generate-song"]):::trig
    n1["Tunova: start generation"]:::act
    n2["Wait for render"]:::act
    n3["Tunova: get result"]:::act
    n4["Return audio URL"]:::act
    n0 --> n1
    n1 --> n2
    n2 --> n3
    n3 --> n4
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

- E-06 webhook 'POST /generate-song' has no authentication; add header auth or verify a signature in code
- E-04 'Tunova: start generation' carries a credential id from another instance; reselect it after import
- E-05 'Tunova: start generation' has neither retry nor an error path
- E-05 'Tunova: start generation' has no timeout
- E-04 'Tunova: get result' carries a credential id from another instance; reselect it after import
- E-05 'Tunova: get result' has neither retry nor an error path
- E-05 'Tunova: get result' has no timeout

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Other_Integrations_and_Use_Cases/Tunova%20-%20Generate%20a%20song%20via%20webhook.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
