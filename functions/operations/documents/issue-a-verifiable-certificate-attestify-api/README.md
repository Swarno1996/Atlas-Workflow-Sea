# Issue a Verifiable Certificate (Attestify API)

POST recipient and course data to a free API and receive a permanent, tamper-evident public verify page (Ed25519-signed — change one character and verification fails). Core HTTP node; no API key, no signup.

**Function:** Operations, HR and finance / documents  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** core nodes only  
**AI:** none  
**Credentials to create:** none  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When clicking 'Execute workflow'"]):::trig
    n1["Issue certificate (Attestify)"]:::act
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

- E-05 'Issue certificate (Attestify)' has neither retry nor an error path
- E-05 'Issue certificate (Attestify)' has no timeout

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Other_Integrations_and_Use_Cases/Issue%20a%20verifiable%20certificate%20%28Attestify%29.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
