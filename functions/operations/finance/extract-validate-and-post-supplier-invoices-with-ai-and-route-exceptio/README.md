# Extract, validate and post supplier invoices with AI and route exceptions for review

Extracts supplier, TRN, invoice number, date, totals and lines from the invoice, validates them against the supplier master and open purchase orders (duplicates, arithmetic, VAT, PO match, approval limits), then posts the bill, opens a review ticket with the reasons, or rejects it and alerts accounts payable.

**Function:** Operations, HR and finance / finance  
**Tool:** n8n  
**Trigger:** webhook  
**Apps:** core nodes only  
**AI:** none  
**Credentials to create:** none  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Webhook: invoice received (email, drive or upload)"]):::trig
    n1["Config"]:::act
    n2["AI: extract fields from document"]:::act
    n3["Accounting: supplier master"]:::act
    n4["Accounting: open purchase orders"]:::act
    n5["Merge lookups"]:::act
    n6[["Validate: TRN, duplicate, totals, PO match, limit"]]:::code
    n7{"Route by status"}:::dec
    n8["Accounting: post bill"]:::act
    n9["Review queue: human check"]:::act
    n10["Slack: rejected, AP notified"]:::act
    n11[["Outcome"]]:::code
    n12["Respond 200 (invoice handled)"]:::act
    n13(["Error trigger"]):::trig
    n14["Config (errors)"]:::act
    n15["Alert ops (Slack)"]:::act
    n0 --> n1
    n1 --> n2
    n2 --> n3
    n2 --> n4
    n3 --> n5
    n4 --> n5
    n5 --> n6
    n6 --> n7
    n7 -->|AUTO_APPROVE| n8
    n7 -->|REVIEW| n9
    n7 -->|REJECT| n10
    n8 --> n11
    n9 --> n11
    n10 --> n11
    n11 --> n12
    n13 --> n14
    n14 --> n15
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

- E-06 webhook 'Webhook: invoice received (email, drive or upload)' has no authentication; add header auth or verify a signature in code
- E-05 'AI: extract fields from document' has no timeout
- E-05 'Accounting: supplier master' has no timeout
- E-05 'Accounting: open purchase orders' has no timeout
- E-05 'Accounting: post bill' has no timeout
- E-05 'Review queue: human check' has no timeout
- E-05 'Slack: rejected, AP notified' has no timeout
- E-05 'Alert ops (Slack)' has no timeout

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/PDF_and_Document_Processing/Extract%2C%20validate%20and%20post%20supplier%20invoices%20with%20AI%20and%20route%20exceptions%20for%20review.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
