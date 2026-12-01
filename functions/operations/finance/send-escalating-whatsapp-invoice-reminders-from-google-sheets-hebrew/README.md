# Send Escalating WhatsApp Invoice Reminders from Google Sheets (Hebrew)

Send Escalating WhatsApp Invoice Reminders from Google Sheets (Hebrew) How it works This workflow runs every morning at 09:00 to check a Google Sheet for open invoices.

**Function:** Operations, HR and finance / finance  
**Tool:** n8n  
**Trigger:** scheduleTrigger  
**Apps:** Google Sheets  
**AI:** none  
**Credentials to create:** googleSheetsOAuth2Api, httpHeaderAuth  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When Each Day at 09:00"]):::trig
    n1["Read Invoices from Sheets"]:::act
    n2[["Calculate Overdue Tier"]]:::code
    n3["Post WhatsApp Reminder"]:::act
    n4["Update Sent Status in Sheets"]:::act
    n1 --> n2
    n0 --> n1
    n3 --> n4
    n2 --> n3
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

- E-05 'Post WhatsApp Reminder' has neither retry nor an error path
- E-05 'Post WhatsApp Reminder' has no timeout

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/WhatsApp/Send%20Escalating%20WhatsApp%20Invoice%20Reminders%20from%20Google%20Sheets%20%28Hebrew%29.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
