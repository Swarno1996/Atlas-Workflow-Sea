# Telegram AI Bot: NeurochainAI Text & Image

Integrates NeurochainAI API for text and image generation inside Telegram, enabling creative media interactions.

**Function:** AI building blocks / vision and media  
**Tool:** n8n  
**Trigger:** telegramTrigger  
**Apps:** Telegram  
**AI:** none  
**Credentials to create:** telegramApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Telegram Trigger"]):::trig
    n1[["Code"]]:::code
    n2["HTTP Request3"]:::act
    n3["Telegram2"]:::act
    n4["Telegram1"]:::act
    n5["Telegram4"]:::act
    n6["Telegram3"]:::act
    n7["Telegram5"]:::act
    n8["Telegram6"]:::act
    n9["Telegram7"]:::act
    n10["NeurochainAI - REST API"]:::act
    n11["TYPING - ACTION"]:::act
    n12["AI Response"]:::act
    n13["No response"]:::act
    n14["Prompt too short"]:::act
    n15{"Switch2"}:::dec
    n16[["Code1"]]:::code
    n17{"Switch"}:::dec
    n18["NeurochainAI - Flux"]:::act
    n19{"Switch1"}:::dec
    n1 --> n2
    n16 --> n3
    n17 -->|Flux| n16
    n17 -->|text| n11
    n17 -->|DM Text| n11
    n19 --> n8
    n19 --> n6
    n15 --> n13
    n15 --> n14
    n4 --> n5
    n3 --> n18
    n6 --> n7
    n8 --> n9
    n2 --> n4
    n11 --> n10
    n0 --> n17
    n18 --> n1
    n18 --> n19
    n10 --> n12
    n10 --> n15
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

- E-04 'Telegram Trigger' carries a credential id from another instance; reselect it after import
- E-05 'HTTP Request3' has neither retry nor an error path
- E-05 'HTTP Request3' has no timeout
- E-04 'Telegram2' carries a credential id from another instance; reselect it after import
- E-04 'Telegram1' carries a credential id from another instance; reselect it after import
- E-04 'Telegram4' carries a credential id from another instance; reselect it after import
- E-04 'Telegram3' carries a credential id from another instance; reselect it after import
- E-04 'Telegram5' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Telegram/Telegram%20AI%20Bot_%20NeurochainAI%20Text%20%26%20Image%20-%20NeurochainAI%20Basic%20API%20Integration.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
