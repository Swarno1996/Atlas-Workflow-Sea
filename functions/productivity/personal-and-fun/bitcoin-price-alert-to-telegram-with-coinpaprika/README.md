# Bitcoin price alert to Telegram with CoinPaprika

Polls the keyless CoinPaprika API on a schedule and sends a Telegram alert when Bitcoin moves 5% or more in 24h. No API key or signup required; swap the coin id to track any asset.

**Function:** Personal productivity / personal and fun  
**Tool:** n8n  
**Trigger:** scheduleTrigger  
**Apps:** Telegram  
**AI:** none  
**Credentials to create:** none  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Every 15 minutes"]):::trig
    n1["Get BTC price (CoinPaprika)"]:::act
    n2{"Big 24h move?"}:::dec
    n3["Send Telegram alert"]:::act
    n0 --> n1
    n1 --> n2
    n2 -->|yes| n3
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

- E-05 'Get BTC price (CoinPaprika)' has neither retry nor an error path
- E-05 'Get BTC price (CoinPaprika)' has no timeout

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Telegram/Bitcoin%20price%20alert%20to%20Telegram%20with%20CoinPaprika.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
