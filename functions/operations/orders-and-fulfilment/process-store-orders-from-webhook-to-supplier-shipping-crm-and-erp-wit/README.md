# Process store orders from webhook to supplier, shipping, CRM and ERP with stock checks

Verifies the store webhook signature, de-duplicates by order id, checks supplier stock, then raises the purchase order, shipping label, customer email, CRM upsert and ERP inventory update, or tags a backorder with the lead time; a scheduled branch syncs inventory to the CRM and posts a low stock digest.

**Function:** Operations, HR and finance / orders and fulfilment  
**Tool:** n8n  
**Trigger:** webhook  
**Apps:** core nodes only  
**AI:** none  
**Credentials to create:** none  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Webhook: store order paid (Shopify / WooCommerce / Salla)"]):::trig
    n1["Config"]:::act
    n2[["Verify HMAC, normalise, idempotency"]]:::code
    n3{"First delivery?"}:::dec
    n4["Supplier API: stock check"]:::act
    n5{"In stock?"}:::dec
    n6["Supplier API: place PO"]:::act
    n7["Shipping API: create label + tracking"]:::act
    n8["Customer: shipping email"]:::act
    n9["CRM: upsert customer + order"]:::act
    n10["ERP: inventory sync"]:::act
    n11["CRM: tag BACKORDER"]:::act
    n12["Customer: backorder email"]:::act
    n13["Ops alert (Slack)"]:::act
    n14[["Respond to webhook"]]:::code
    n15[["Skip duplicate delivery"]]:::code
    n16(["Every 6 h: ERP to CRM inventory sync"]):::trig
    n17["ERP: read inventory"]:::act
    n18[["Low-stock rule (≤5)"]]:::code
    n19["Post inventory digest"]:::act
    n20(["Error trigger"]):::trig
    n21["Alert ops"]:::act
    n22["Config (schedule)"]:::act
    n23["Config (errors)"]:::act
    n0 --> n1
    n1 --> n2
    n2 --> n3
    n3 -->|yes| n4
    n3 -->|no| n15
    n4 --> n5
    n5 -->|yes| n6
    n5 -->|no| n11
    n6 --> n7
    n7 --> n8
    n8 --> n9
    n9 --> n10
    n10 --> n14
    n11 --> n12
    n12 --> n13
    n13 --> n14
    n16 --> n22
    n17 --> n18
    n18 --> n19
    n20 --> n23
    n22 --> n17
    n23 --> n21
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

- E-06 webhook 'Webhook: store order paid (Shopify / WooCommerce / Salla)' has no authentication; add header auth or verify a signature in code
- E-05 'Supplier API: stock check' has no timeout
- E-05 'Supplier API: place PO' has no timeout
- E-05 'Shipping API: create label + tracking' has no timeout
- E-05 'Customer: shipping email' has neither retry nor an error path
- E-05 'Customer: shipping email' has no timeout
- E-05 'CRM: upsert customer + order' has neither retry nor an error path
- E-05 'CRM: upsert customer + order' has no timeout

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Other_Integrations_and_Use_Cases/Process%20store%20orders%20from%20webhook%20to%20supplier%2C%20shipping%2C%20CRM%20and%20ERP%20with%20stock%20checks.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
