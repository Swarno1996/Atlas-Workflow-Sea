# Capture WhatsApp Leads to Google Sheets with Instant Hebrew Auto-Reply

Capture WhatsApp leads into Google Sheets Every incoming WhatsApp message becomes a lead row in Google Sheets, and the sender instantly gets a confirmation reply in Hebrew.

**Function:** Sales / inbound and qualification  
**Tool:** n8n  
**Trigger:** webhook  
**Apps:** Google Sheets  
**AI:** none  
**Credentials to create:** googleSheetsOAuth2Api, httpHeaderAuth  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["WhatsApp Incoming Message"]):::trig
    n1[["Normalize Lead Data"]]:::code
    n2["Add Lead to Google Sheets"]:::act
    n3["Send WhatsApp Auto-Reply (WAHA)"]:::act
    n0 --> n1
    n1 --> n2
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

- E-06 webhook 'WhatsApp Incoming Message' has no authentication; add header auth or verify a signature in code
- E-05 'Send WhatsApp Auto-Reply (WAHA)' has neither retry nor an error path
- E-05 'Send WhatsApp Auto-Reply (WAHA)' has no timeout

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/WhatsApp/Capture%20WhatsApp%20Leads%20to%20Google%20Sheets%20with%20Instant%20Hebrew%20Auto-Reply.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
