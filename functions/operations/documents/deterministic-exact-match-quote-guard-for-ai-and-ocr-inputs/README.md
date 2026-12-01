# Deterministic Exact-Match Quote Guard for AI and OCR Inputs

Validates untrusted extracted line items, accepts only exact synthetic catalog references, ignores claimed prices, and returns HTTP 422 with `NEEDS_REVIEW` and no total for caller-side handling.

**Function:** Operations, HR and finance / documents  
**Tool:** n8n  
**Trigger:** webhook  
**Apps:** core nodes only  
**AI:** none  
**Credentials to create:** none  
**Checked:** lint and import

```mermaid
flowchart LR
    n0[["Build Rejected Response"]]:::code
    n1(["Receive Synthetic Request"]):::trig
    n2[["Validate Untrusted Extraction"]]:::code
    n3{"Is Input Valid"}:::dec
    n4[["Exact Match and Calculate"]]:::code
    n5{"Is Quote Ready"}:::dec
    n6["Respond Quotable"]:::act
    n7["Respond Needs Review"]:::act
    n8["Respond Rejected"]:::act
    n1 --> n2
    n2 --> n3
    n3 -->|yes| n4
    n3 -->|no| n0
    n4 --> n5
    n5 -->|yes| n6
    n5 -->|no| n7
    n0 --> n8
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

- E-06 webhook 'Receive Synthetic Request' has no authentication; add header auth or verify a signature in code

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Other_Integrations_and_Use_Cases/Deterministic%20Exact-Match%20Quote%20Guard%20for%20AI%20and%20OCR%20Inputs.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
