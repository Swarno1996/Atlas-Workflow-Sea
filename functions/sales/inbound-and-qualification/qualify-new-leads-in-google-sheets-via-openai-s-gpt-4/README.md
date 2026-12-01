# Qualify new leads in Google Sheets via OpenAI's GPT-4

Uses OpenAI's GPT-4 to analyze and qualify new leads entered into a Google Sheet, helping sales teams prioritize their outreach.

**Function:** Sales / inbound and qualification  
**Tool:** n8n  
**Trigger:** googleSheetsTrigger  
**Apps:** Google Sheets, OpenAI  
**AI:** none  
**Credentials to create:** googleSheetsOAuth2Api, googleSheetsTriggerOAuth2Api, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0["Merge"]:::act
    n1["Update lead status"]:::act
    n2["Extract JSON reply"]:::act
    n3["Qualify leads with GPT"]:::act
    n4(["Check for new entries"]):::trig
    n0 --> n1
    n2 --> n0
    n4 --> n0
    n4 --> n3
    n3 --> n2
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

- E-04 'Update lead status' carries a credential id from another instance; reselect it after import
- E-04 'Qualify leads with GPT' carries a credential id from another instance; reselect it after import
- E-04 'Check for new entries' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Google_Drive_and_Google_Sheets/Qualify%20new%20leads%20in%20Google%20Sheets%20via%20OpenAI_s%20GPT-4.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
