# Email Summary Agent

- Starts the workflow every day at 7 AM. - Adjust the time if you want the workflow to run at a different hour.

**Function:** Personal productivity / email and calendar  
**Tool:** n8n  
**Trigger:** scheduleTrigger  
**Apps:** Gmail  
**AI:** AI nodes  
**Credentials to create:** gmailOAuth2, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Daily 7AM Trigger"]):::trig
    n1["Fetch Emails - Past 24 Hours"]:::act
    n2["Organize Email Data - Morning"]:::act
    n3>"Summarize Emails with OpenAI - Morning"]:::ai
    n4["Send Summary - Morning"]:::act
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

## Before you run it

The GTM-Atlas linter flags these; fix them for production use:

- E-04 'Fetch Emails - Past 24 Hours' carries a credential id from another instance; reselect it after import
- E-04 'Summarize Emails with OpenAI - Morning' carries a credential id from another instance; reselect it after import
- E-04 'Send Summary - Morning' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Gmail_and_Email_Automation/Email%20Summary%20Agent.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
