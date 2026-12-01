# Extract spend details (template)

A. Get data - Set up labels in Gmail - Suggested using Gmail filters to move emails to labels automatically B.

**Function:** Operations, HR and finance / finance  
**Tool:** n8n  
**Trigger:** gmailTrigger  
**Apps:** Gmail, Google Sheets  
**AI:** AI nodes, Google Gemini, LmChatGroq  
**Credentials to create:** gmailOAuth2, googlePalmApi, googleSheetsOAuth2Api, groqApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Get invoice"]):::trig
    n1(["Get payment"]):::trig
    n2["Extract invoice"]:::act
    n3["Extract payment"]:::act
    n4["HTML"]:::act
    n5["Split Out"]:::act
    n6>"Structured Output Parser1"]:::ai
    n7>"Google Gemini Chat Model1"]:::ai
    n8["Send"]:::act
    n9["Set data 0"]:::act
    n10["Set data 1"]:::act
    n11["Set data 2"]:::act
    n12["Invoice data"]:::act
    n13["Payment data"]:::act
    n14{"Switch"}:::dec
    n15>"Groq Chat Model"]:::ai
    n16>"Structured Output Parser"]:::ai
    n17["Send1"]:::act
    n18>"Extract details1"]:::ai
    n19["Merge"]:::act
    n20>"Extract details"]:::ai
    n4 --> n5
    n19 --> n20
    n14 -->|Multiple payment info in one mail| n4
    n14 -->|One payment info in one mail| n10
    n14 -->|Invoices| n11
    n5 --> n9
    n9 --> n19
    n10 --> n19
    n11 --> n18
    n0 --> n2
    n1 --> n3
    n12 --> n14
    n13 --> n14
    n20 --> n8
    n2 --> n12
    n3 --> n13
    n15 -.-> n18
    n18 --> n17
    n16 -.-> n18
    n7 -.-> n20
    n6 -.-> n20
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

- E-04 'Get invoice' carries a credential id from another instance; reselect it after import
- E-04 'Get payment' carries a credential id from another instance; reselect it after import
- E-04 'Google Gemini Chat Model1' carries a credential id from another instance; reselect it after import
- E-04 'Send' carries a credential id from another instance; reselect it after import
- E-04 'Groq Chat Model' carries a credential id from another instance; reselect it after import
- E-04 'Send1' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Gmail_and_Email_Automation/Extract%20spending%20history%20from%20gmail%20to%20google%20sheet.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
