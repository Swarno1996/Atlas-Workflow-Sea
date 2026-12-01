# Inbox Rail Audit - Gmail payment rails to Google Sheets

One pass over ~13 months of Gmail receipt metadata. Groups charges by payment rail (PayPal, Apple/Apple Pay, Google Play/Pay, Stripe/Paddle, SEPA/incasso, Klarna), writes amount/last4/VERIFIED evidence to Google Sheets. No PDF download, no mailbox writes, no LLM.

**Function:** Operations, HR and finance / finance  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** Gmail, Google Sheets  
**AI:** none  
**Credentials to create:** gmailOAuth2, googleSheetsOAuth2Api  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When clicking ‘Execute workflow’"]):::trig
    n1["Set window"]:::act
    n2["Gmail PayPal"]:::act
    n3["Gmail Apple"]:::act
    n4["Gmail Google Play"]:::act
    n5["Gmail Google Pay"]:::act
    n6["Gmail Stripe/Paddle"]:::act
    n7["Gmail SEPA"]:::act
    n8["Gmail Klarna"]:::act
    n9["Wait for all rails"]:::act
    n10[["Classify rails"]]:::code
    n11["Append sheet"]:::act
    n0 --> n1
    n1 --> n2
    n1 --> n3
    n1 --> n4
    n1 --> n5
    n1 --> n6
    n1 --> n7
    n1 --> n8
    n2 --> n9
    n3 --> n9
    n4 --> n9
    n5 --> n9
    n6 --> n9
    n7 --> n9
    n8 --> n9
    n9 --> n10
    n10 --> n11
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

- E-04 'Gmail PayPal' carries a credential id from another instance; reselect it after import
- E-04 'Gmail Apple' carries a credential id from another instance; reselect it after import
- E-04 'Gmail Google Play' carries a credential id from another instance; reselect it after import
- E-04 'Gmail Google Pay' carries a credential id from another instance; reselect it after import
- E-04 'Gmail Stripe/Paddle' carries a credential id from another instance; reselect it after import
- E-04 'Gmail SEPA' carries a credential id from another instance; reselect it after import
- E-04 'Gmail Klarna' carries a credential id from another instance; reselect it after import
- E-04 'Append sheet' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Gmail_and_Email_Automation/Inbox%20Rail%20Audit%20-%20Gmail%20payment%20rails%20to%20Google%20Sheets.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
