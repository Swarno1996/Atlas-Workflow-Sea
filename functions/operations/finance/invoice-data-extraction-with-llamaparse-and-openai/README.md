# Invoice data extraction with LlamaParse and OpenAI

This workflow extracts structured data from invoices using LlamaParse and OpenAI, then processes it with a structured output parser for detailed invoice data extraction.

**Function:** Operations, HR and finance / finance  
**Tool:** n8n  
**Trigger:** gmailTrigger  
**Apps:** Gmail, Google Sheets  
**AI:** AI nodes  
**Credentials to create:** gmailOAuth2, googleSheetsOAuth2Api, httpHeaderAuth, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0>"OpenAI Model"]:::ai
    n1>"Structured Output Parser"]:::ai
    n2["Upload to LlamaParse"]:::act
    n3(["Receiving Invoices"]):::trig
    n4["Append to Reconciliation Sheet"]:::act
    n5["Get Processing Status"]:::act
    n6["Wait to stay within service limits"]:::act
    n7{"Is Job Ready?"}:::dec
    n8["Add invoice synced Label"]:::act
    n9["Get Parsed Invoice Data"]:::act
    n10["Map Output"]:::act
    n11>"Apply Data Extraction Rules"]:::ai
    n12{"Should Process Email?"}:::dec
    n13["Split Out Labels"]:::act
    n14["Get Labels Names"]:::act
    n15["Combine Label Names"]:::act
    n16["Email with Label Names"]:::act
    n10 --> n4
    n0 -.-> n11
    n7 -->|SUCCESS| n9
    n7 -->|PENDING| n6
    n14 --> n15
    n13 --> n14
    n3 --> n13
    n3 --> n16
    n15 --> n16
    n2 --> n5
    n5 --> n7
    n12 -->|yes| n2
    n16 --> n12
    n9 --> n11
    n1 -.-> n11
    n11 --> n10
    n4 --> n8
    n6 --> n5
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

- E-04 'OpenAI Model' carries a credential id from another instance; reselect it after import
- E-04 'Upload to LlamaParse' carries a credential id from another instance; reselect it after import
- E-05 'Upload to LlamaParse' has neither retry nor an error path
- E-05 'Upload to LlamaParse' has no timeout
- E-04 'Receiving Invoices' carries a credential id from another instance; reselect it after import
- E-04 'Append to Reconciliation Sheet' carries a credential id from another instance; reselect it after import
- E-04 'Get Processing Status' carries a credential id from another instance; reselect it after import
- E-05 'Get Processing Status' has neither retry nor an error path

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/PDF_and_Document_Processing/Invoice%20data%20extraction%20with%20LlamaParse%20and%20OpenAI.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
