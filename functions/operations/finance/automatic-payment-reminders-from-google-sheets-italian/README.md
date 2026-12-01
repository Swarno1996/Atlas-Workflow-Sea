# Automatic payment reminders from Google Sheets (Italian)

Checks an invoices sheet every weekday morning and emails polite payment reminders for invoices due within 3 days or overdue. Docs in Italian.

**Function:** Operations, HR and finance / finance  
**Tool:** n8n  
**Trigger:** scheduleTrigger  
**Apps:** Gmail, Google Sheets  
**AI:** none  
**Credentials to create:** gmailOAuth2, googleSheetsOAuth2Api  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Ogni mattina alle 8 (lun-ven)"]):::trig
    n1["Leggi fatture"]:::act
    n2[["Trova scadenze imminenti"]]:::code
    n3["Invia sollecito"]:::act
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

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Google_Drive_and_Google_Sheets/Automatic%20payment%20reminders%20from%20Google%20Sheets%20%28Italian%29.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
