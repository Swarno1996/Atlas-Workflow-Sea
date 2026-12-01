# AI agent: expense tracker in Google Sheets and n8n chat

Save your expenses via chat message. LLM will parse your message to structured JSON and save as a new row into Google Sheet.

**Function:** Operations, HR and finance / finance  
**Tool:** n8n  
**Trigger:** chatTrigger  
**Apps:** Google Sheets  
**AI:** AI nodes, OpenAI  
**Credentials to create:** googleSheetsOAuth2Api, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0>"AI Agent"]:::ai
    n1(["When chat message received"]):::trig
    n2(["Workflow Input Trigger"]):::trig
    n3>"OpenAI Chat Model"]:::ai
    n4>"Window Buffer Memory"]:::ai
    n5>"OpenAI Chat Model1"]:::ai
    n6>"Expense text to JSON parser"]:::ai
    n7["Save expense into Google Sheets"]:::act
    n8>"Parse msg and save to Sheets"]:::ai
    n3 -.-> n0
    n5 -.-> n6
    n4 -.-> n0
    n2 --> n6
    n1 --> n0
    n6 --> n7
    n8 -.-> n0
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

- E-04 'OpenAI Chat Model' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat Model1' carries a credential id from another instance; reselect it after import
- E-04 'Save expense into Google Sheets' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Google_Drive_and_Google_Sheets/Simple%20Expense%20Tracker%20with%20n8n%20Chat%2C%20AI%20Agent%20and%20Google%20Sheets.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
