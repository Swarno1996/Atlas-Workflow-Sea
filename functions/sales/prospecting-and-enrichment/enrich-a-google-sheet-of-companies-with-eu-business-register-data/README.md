# Enrich a Google Sheet of companies with EU business register data

Takes a column of company names from a Google Sheet, looks each one up in the official register of seven European countries, and writes the registration number, VAT number, status and address back to the sheet.

**Function:** Sales / prospecting and enrichment  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** Apify, Google Sheets  
**AI:** none  
**Credentials to create:** googleSheetsOAuth2Api  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Run it"]):::trig
    n1["Read the sheet"]:::act
    n2["Look up the official register"]:::act
    n3["Keep the columns worth writing back"]:::act
    n4["Write it back to the sheet"]:::act
    n0 --> n1
    n1 --> n2
    n2 --> n3
    n3 --> n4
    classDef trig fill:#efe5cf,stroke:#2a2018,color:#2a2018
    classDef dec fill:#fff8e8,stroke:#9a2a1c,color:#2a2018
    classDef code fill:#e6efe9,stroke:#2f5d50,color:#1d332c
    classDef store fill:#e9e4f2,stroke:#4b3d78,color:#2a2240
    classDef sub fill:#e3edf5,stroke:#2b4f6e,color:#1c3247
    classDef ai fill:#f6e7e1,stroke:#9a2a1c,color:#3d1a12
    classDef act fill:#ffffff,stroke:#6b5f50,color:#2a2018
```

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Google_Drive_and_Google_Sheets/Enrich%20a%20Google%20Sheet%20of%20companies%20with%20EU%20business%20register%20data.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
