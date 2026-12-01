# Website leads to Google Sheets with Telegram alert and auto-reply (Italian)

Captures website form leads via webhook, appends them to Google Sheets, alerts the owner on Telegram and sends a courtesy reply to the lead. Docs in Italian.

**Function:** Sales / inbound and qualification  
**Tool:** n8n  
**Trigger:** webhook  
**Apps:** Gmail, Google Sheets, Telegram  
**AI:** none  
**Credentials to create:** gmailOAuth2, googleSheetsOAuth2Api  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Nuovo lead dal sito"]):::trig
    n1["Estrai campi del lead"]:::act
    n2["Salva nel Registro Lead"]:::act
    n3["Avvisami su Telegram"]:::act
    n4["Email di cortesia al cliente"]:::act
    n0 --> n1
    n1 --> n2
    n2 --> n3
    n2 --> n4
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

- E-06 webhook 'Nuovo lead dal sito' has no authentication; add header auth or verify a signature in code

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Google_Drive_and_Google_Sheets/Website%20leads%20to%20Google%20Sheets%20with%20Telegram%20alert%20and%20auto-reply%20%28Italian%29.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
