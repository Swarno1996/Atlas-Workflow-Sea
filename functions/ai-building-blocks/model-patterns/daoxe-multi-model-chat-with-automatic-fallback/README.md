# DaoXE Multi-Model Chat with Automatic Fallback

Calls a primary model and, if it errors, automatically retries the same prompt on a fallback model — all through one OpenAI-compatible API key (DaoXE gateway). Pure HTTP nodes, so it runs on any n8n version.

**Function:** AI building blocks / model patterns  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** core nodes only  
**AI:** none  
**Credentials to create:** httpHeaderAuth  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When clicking 'Test workflow'"]):::trig
    n1["Set inputs"]:::act
    n2["Primary model (DaoXE)"]:::act
    n3["Fallback model (DaoXE)"]:::act
    n4["Answer (primary)"]:::act
    n5["Answer (fallback)"]:::act
    n0 --> n1
    n1 --> n2
    n2 --> n4
    n2 --> n3
    n3 --> n5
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

- E-04 'Primary model (DaoXE)' carries a credential id from another instance; reselect it after import
- E-05 'Primary model (DaoXE)' has no timeout
- E-04 'Fallback model (DaoXE)' carries a credential id from another instance; reselect it after import
- E-05 'Fallback model (DaoXE)' has neither retry nor an error path
- E-05 'Fallback model (DaoXE)' has no timeout

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/DaoXE%20Multi-Model%20Chat%20with%20Automatic%20Fallback.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
