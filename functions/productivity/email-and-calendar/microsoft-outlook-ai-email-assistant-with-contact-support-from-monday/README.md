# Microsoft Outlook AI Email Assistant with contact support from Monday and Airtable

An AI-powered assistant for Outlook that processes emails, sanitizes content, and assigns categories using rules from Airtable. Integrates with Monday.com for contact support.

**Function:** Personal productivity / email and calendar  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** Airtable, MicrosoftOutlook, MondayCom  
**AI:** AI nodes, OpenAI  
**Credentials to create:** airtableTokenApi, microsoftOutlookOAuth2Api, mondayComApi, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When clicking ‘Test workflow’"]):::trig
    n1["Microsoft Outlook23"]:::act
    n2>"OpenAI Chat Model"]:::ai
    n3["Set Category"]:::act
    n4>"Structured Output Parser"]:::ai
    n5{"If"}:::dec
    n6["Set Importance"]:::act
    n7>"AI: Analyse Email"]:::ai
    n8(["Check Mail Schedule Trigger"]):::trig
    n9(["Update Contacts Schedule Trigger"]):::trig
    n10["Monday.com - Get Contacts"]:::act
    n11["Airtable - Contacts"]:::act
    n12["Convert to Markdown"]:::act
    n13["Email Messages"]:::act
    n14["Rules"]:::act
    n15["Categories"]:::act
    n16["Delete Rules"]:::act
    n17["Contact"]:::act
    n18["Loop Over Items"]:::act
    n19["Merge"]:::act
    n5 -->|yes| n6
    n5 -->|no| n18
    n19 --> n7
    n14 --> n19
    n17 --> n19
    n15 --> n19
    n16 --> n19
    n3 --> n5
    n13 --> n18
    n6 --> n18
    n18 --> n17
    n7 --> n3
    n2 -.-> n7
    n12 --> n13
    n1 --> n12
    n4 -.-> n7
    n10 --> n11
    n8 --> n1
    n9 --> n10
    n0 --> n1
    n0 --> n14
    n0 --> n15
    n0 --> n16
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

- E-04 'Microsoft Outlook23' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat Model' carries a credential id from another instance; reselect it after import
- E-04 'Set Category' carries a credential id from another instance; reselect it after import
- E-04 'Set Importance' carries a credential id from another instance; reselect it after import
- E-04 'Monday.com - Get Contacts' carries a credential id from another instance; reselect it after import
- E-04 'Airtable - Contacts' carries a credential id from another instance; reselect it after import
- E-04 'Rules' carries a credential id from another instance; reselect it after import
- E-04 'Categories' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Gmail_and_Email_Automation/Microsoft%20Outlook%20AI%20Email%20Assistant%20with%20contact%20support%20from%20Monday%20and%20Airtable.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
