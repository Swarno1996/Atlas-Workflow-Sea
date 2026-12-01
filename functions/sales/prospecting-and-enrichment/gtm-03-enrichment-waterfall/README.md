# GTM-03 Enrichment waterfall

Sub-workflow. Asks providers in order and stops at the first verified result. No provider answer means no email: addresses are never guessed.

**Function:** Sales / prospecting and enrichment  
**Tool:** n8n  
**Trigger:** executeWorkflowTrigger  
**Apps:** core nodes only  
**AI:** none  
**Credentials to create:** httpHeaderAuth, httpQueryAuth  
**Checked:** unit and e2e

```mermaid
flowchart LR
    n0(["Start"]):::trig
    n1["Config"]:::act
    n2["Ask Hunter"]:::act
    n3[["Normalize Hunter"]]:::code
    n4{"Hunter found?"}:::dec
    n5["Ask Prospeo"]:::act
    n6[["Normalize Prospeo"]]:::code
    n7{"Prospeo found?"}:::dec
    n8["Ask Lusha"]:::act
    n9[["Normalize Lusha"]]:::code
    n10{"Lusha found?"}:::dec
    n11["Collect result"]:::act
    n12{"Has an email?"}:::dec
    n13["Verify with NeverBounce"]:::act
    n14[["Finalize"]]:::code
    n0 --> n1
    n1 --> n2
    n2 --> n3
    n3 --> n4
    n4 -->|yes| n11
    n4 -->|no| n5
    n5 --> n6
    n6 --> n7
    n7 -->|yes| n11
    n7 -->|no| n8
    n8 --> n9
    n9 --> n10
    n10 -->|yes| n11
    n10 -->|no| n11
    n11 --> n12
    n12 -->|yes| n13
    n12 -->|no| n14
    n13 --> n14
    classDef trig fill:#efe5cf,stroke:#2a2018,color:#2a2018
    classDef dec fill:#fff8e8,stroke:#9a2a1c,color:#2a2018
    classDef code fill:#e6efe9,stroke:#2f5d50,color:#1d332c
    classDef store fill:#e9e4f2,stroke:#4b3d78,color:#2a2240
    classDef sub fill:#e3edf5,stroke:#2b4f6e,color:#1c3247
    classDef ai fill:#f6e7e1,stroke:#9a2a1c,color:#3d1a12
    classDef act fill:#ffffff,stroke:#6b5f50,color:#2a2018
```

## Credit

GTM-Atlas (MIT), built and tested with fixtures and an n8n end to end run. Original: https://github.com/Swarno1996/GTM-Atlas/tree/main/flows/gtm-03-enrichment-waterfall

License: MIT. Changes here: credential ids, pinned data and instance ids removed; nothing else.
