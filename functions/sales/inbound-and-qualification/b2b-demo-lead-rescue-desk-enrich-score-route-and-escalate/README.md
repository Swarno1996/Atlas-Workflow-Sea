# B2B Demo Lead Rescue Desk - Enrich, Score, Route, and Escalate

Receives website leads by webhook, validates contact data, enriches page context, scores and routes each lead, logs the audit trail in Google Sheets, and sends tiered Gmail alerts with an executive SLA escalation path.

**Function:** Sales / inbound and qualification  
**Tool:** n8n  
**Trigger:** webhook  
**Apps:** Gmail, Google Sheets  
**AI:** none  
**Credentials to create:** gmailOAuth2, googleSheetsOAuth2Api  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Lead Intake Webhook"]):::trig
    n1[["Normalize, Score, and Assign Owner"]]:::code
    n2{"Has Usable Contact?"}:::dec
    n3["Build Missing Contact Response"]:::act
    n4["Respond Missing Contact"]:::act
    n5["Fetch Submitted Page Context"]:::act
    n6[["Extract Page Signals"]]:::code
    n7["Build Audit Row"]:::act
    n8["Append Lead Audit Row"]:::act
    n9{"Route by Priority"}:::dec
    n10["Build Hot Lead Alert"]:::act
    n11["Send Hot Lead Gmail Alert"]:::act
    n12["Build Review Queue Alert"]:::act
    n13["Send Review Queue Gmail Alert"]:::act
    n14["Build Normal Lead Note"]:::act
    n15["Send Normal Lead Gmail Alert"]:::act
    n16{"Needs Executive Escalation?"}:::dec
    n17["Send Executive Escalation"]:::act
    n18["Build Success Response"]:::act
    n19["Respond Success"]:::act
    n0 --> n1
    n1 --> n2
    n2 -->|yes| n5
    n2 -->|no| n3
    n3 --> n4
    n5 --> n6
    n6 --> n7
    n7 --> n8
    n8 --> n9
    n9 --> n10
    n9 --> n12
    n9 -->|other| n14
    n10 --> n11
    n11 --> n16
    n16 -->|yes| n17
    n16 -->|no| n18
    n17 --> n18
    n12 --> n13
    n13 --> n18
    n14 --> n15
    n15 --> n18
    n18 --> n19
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

- E-06 webhook 'Lead Intake Webhook' has no authentication; add header auth or verify a signature in code
- E-04 'Append Lead Audit Row' carries a credential id from another instance; reselect it after import
- E-04 'Send Hot Lead Gmail Alert' carries a credential id from another instance; reselect it after import
- E-04 'Send Review Queue Gmail Alert' carries a credential id from another instance; reselect it after import
- E-04 'Send Normal Lead Gmail Alert' carries a credential id from another instance; reselect it after import
- E-04 'Send Executive Escalation' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Google_Drive_and_Google_Sheets/B2B%20Demo%20Lead%20Rescue%20Desk%20-%20Enrich%20Score%20Route%20and%20Escalate.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
