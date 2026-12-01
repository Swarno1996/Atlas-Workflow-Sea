# Create and send Pennylane invoices from webhook data

Receives validated invoice data through an HTTP Basic Auth-protected webhook, finds or creates the customer in Pennylane, creates a finalized invoice, optionally emails it through Pennylane, and returns the result.

**Function:** Operations, HR and finance / finance  
**Tool:** n8n  
**Trigger:** webhook  
**Apps:** core nodes only  
**AI:** none  
**Credentials to create:** httpHeaderAuth  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["WH Receive Invoice Data"]):::trig
    n1[["Code Validate Payload"]]:::code
    n2["PL Search Customer"]:::act
    n3{"IF Customer Exists"}:::dec
    n4["PL Create Customer"]:::act
    n5["Set Customer ID"]:::act
    n6["PL Create Invoice"]:::act
    n7[["Code Build Invoice Payload"]]:::code
    n8{"IF Send Email"}:::dec
    n9["Set Output Response"]:::act
    n10["Wait PDF Generation"]:::act
    n11["PL Send Invoice Email"]:::act
    n12["Set Email Attempt"]:::act
    n13{"IF Email Sent"}:::dec
    n14[["Code Evaluate Email Retry"]]:::code
    n15{"IF Can Retry Email"}:::dec
    n16["Set Email Delivery Failed"]:::act
    n0 --> n1
    n1 --> n2
    n2 --> n3
    n3 -->|yes| n5
    n3 -->|no| n4
    n4 --> n5
    n5 --> n7
    n7 --> n6
    n6 --> n8
    n8 -->|yes| n12
    n8 -->|no| n9
    n10 --> n11
    n11 --> n13
    n12 --> n10
    n13 -->|yes| n9
    n13 -->|no| n14
    n14 --> n15
    n15 -->|yes| n12
    n15 -->|no| n16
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

- E-05 'PL Search Customer' has neither retry nor an error path
- E-05 'PL Search Customer' has no timeout
- E-05 'PL Create Customer' has neither retry nor an error path
- E-05 'PL Create Customer' has no timeout
- E-05 'PL Create Invoice' has neither retry nor an error path
- E-05 'PL Create Invoice' has no timeout
- E-05 'PL Send Invoice Email' has neither retry nor an error path
- E-05 'PL Send Invoice Email' has no timeout

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Other_Integrations_and_Use_Cases/Create%20and%20send%20Pennylane%20invoices%20from%20webhook%20data.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
