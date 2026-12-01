# Reconcile Rent Payments with Local Excel Spreadsheet and OpenAI

Reconcile Rent Payments with Local Excel Spreadsheet and OpenAI. See the sticky notes in the workflow for setup.

**Function:** Operations, HR and finance / finance  
**Tool:** n8n  
**Trigger:** localFileTrigger  
**Apps:** LocalFile, ReadWriteFile  
**AI:** AI nodes, OpenAI  
**Credentials to create:** openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Watch For Bank Statements"]):::trig
    n1>"Get Tenant Details"]:::ai
    n2>"Structured Output Parser"]:::ai
    n3["Get Bank Statement File"]:::act
    n4["Get CSV Data"]:::act
    n5["Alert Actions To List"]:::act
    n6>"Get Property Details"]:::ai
    n7["Set Variables"]:::act
    n8[["Append To Spreadsheet"]]:::code
    n9>"OpenAI Chat Model"]:::ai
    n10>"Reconcile Rental Payments"]:::ai
    n4 --> n10
    n7 --> n3
    n9 -.-> n10
    n1 -.-> n10
    n6 -.-> n10
    n5 --> n8
    n3 --> n4
    n2 -.-> n10
    n10 --> n5
    n0 --> n7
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
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/AI_Research_RAG_and_Data_Analysis/Reconcile%20Rent%20Payments%20with%20Local%20Excel%20Spreadsheet%20and%20OpenAI.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
