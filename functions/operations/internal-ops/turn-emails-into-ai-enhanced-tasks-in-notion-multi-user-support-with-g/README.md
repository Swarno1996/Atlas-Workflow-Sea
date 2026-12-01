# Turn Emails into AI-Enhanced Tasks in Notion (Multi-User Support) with Gmail, Airtable and Softr

Transforms emails into AI-enhanced tasks in Notion, supporting multiple users. It integrates with Gmail for email triggers, Airtable for routing, and Softr for a user interface.

**Function:** Operations, HR and finance / internal ops  
**Tool:** n8n  
**Trigger:** gmailTrigger  
**Apps:** Airtable, Gmail  
**AI:** AI nodes, OpenAI  
**Credentials to create:** airtableTokenApi, gmailOAuth2, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0>"OpenAI Chat Model"]:::ai
    n1>"Calculator"]:::ai
    n2>"Structured Output Parser"]:::ai
    n3["Add Label Processed"]:::act
    n4["Active Routes Only"]:::act
    n5["Extract Route ID"]:::act
    n6["Deactivate Route"]:::act
    n7["Add Label Error"]:::act
    n8["Send notification about deactivated route"]:::act
    n9["Send notification about missing route"]:::act
    n10["Get Route by ID"]:::act
    n11["Create Notion Page"]:::act
    n12(["Gmail Trigger"]):::trig
    n13["Filter for unprocessed mails"]:::act
    n14(["When clicking ‘Test workflow’"]):::trig
    n15["Required labels"]:::act
    n16["Globals"]:::act
    n17["No Operation, do nothing"]:::act
    n18[["Format Notion Page Blocks"]]:::code
    n19["Get all labels"]:::act
    n20>"Structured Output Parser1"]:::ai
    n21>"Calculator1"]:::ai
    n22>"OpenAI Chat Model1"]:::ai
    n23>"Generate Actionable Task"]:::ai
    n24>"Get Summary & Meta Data"]:::ai
    n16 --> n13
    n1 -.-> n24
    n21 -.-> n23
    n12 --> n16
    n19 --> n15
    n10 --> n4
    n10 --> n17
    n6 --> n8
    n5 --> n10
    n0 -.-> n24
    n4 --> n23
    n11 --> n3
    n11 --> n6
    n22 -.-> n23
    n24 --> n18
    n23 --> n24
    n17 --> n9
    n2 -.-> n24
    n18 --> n11
    n20 -.-> n23
    n13 --> n5
    n14 --> n19
    n9 --> n7
    n8 --> n7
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
- E-04 'Add Label "Processed"' carries a credential id from another instance; reselect it after import
- E-04 'Deactivate Route' carries a credential id from another instance; reselect it after import
- E-04 'Add Label "Error"' carries a credential id from another instance; reselect it after import
- E-04 'Send notification about deactivated route' carries a credential id from another instance; reselect it after import
- E-04 'Send notification about missing route' carries a credential id from another instance; reselect it after import
- E-04 'Get Route by ID' carries a credential id from another instance; reselect it after import
- E-05 'Create Notion Page' has no timeout

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Notion/Turn%20Emails%20into%20AI-Enhanced%20Tasks%20in%20Notion%20%28Multi-User%20Support%29%20with%20Gmail%2C%20Airtable%20and%20Softr.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
