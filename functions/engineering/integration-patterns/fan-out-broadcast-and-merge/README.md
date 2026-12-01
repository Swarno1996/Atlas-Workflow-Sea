# Fan-Out Broadcast and Merge

Template: Fan-out/merge para broadcast multi-canal - Objetivo: Disparar em paralelo para múltiplos canais e consolidar.

**Function:** Engineering, IT and security / integration patterns  
**Tool:** n8n  
**Trigger:** webhook  
**Apps:** core nodes only  
**AI:** none  
**Credentials to create:** none  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Webhook"]):::trig
    n1["Prepare Message"]:::act
    n2["Broadcast A"]:::act
    n3["Broadcast B"]:::act
    n4["Merge Results"]:::act
    n5["Respond"]:::act
    n0 --> n1
    n1 --> n2
    n1 --> n3
    n2 --> n4
    n3 --> n4
    n4 --> n5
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
- E-05 'Broadcast A' has neither retry nor an error path
- E-05 'Broadcast A' has no timeout
- E-05 'Broadcast B' has neither retry nor an error path
- E-05 'Broadcast B' has no timeout
- E-09 settings.executionOrder is not v1

## Credit

n8n-workflows export collection by Zie619 (MIT). Original: https://github.com/Zie619/n8n-workflows/blob/main/workflows/Templates/9003_FanOut_Broadcast_and_Merge_Webhook.json

License: MIT. Changes here: credential ids, pinned data and instance ids removed; nothing else.
