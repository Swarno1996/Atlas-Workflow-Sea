# Internship Informer

Extracts and parses internship postings from Telegram channels using AI, scrapes application pages via Firecrawl, filters for eligibility, and sends alerts to WhatsApp.

**Function:** Operations, HR and finance / hr and recruiting  
**Tool:** n8n  
**Trigger:** telegramTrigger  
**Apps:** DataTable, Google Calendar, Google Sheets, HttpRequest, Telegram  
**AI:** AI nodes, LmChatGroq, OpenAI  
**Credentials to create:** googleCalendarOAuth2Api, googleSheetsOAuth2Api, groqApi, openAiApi, telegramApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Telegram Trigger"]):::trig
    n1{"Text Guard"}:::dec
    n2>"Splitter Agent"]:::ai
    n3[["JSON Format Fixer"]]:::code
    n4["Loop Over Each Link"]:::act
    n5["Firecrawl Scrape"]:::act
    n6[["Pre-Check"]]:::code
    n7{"For 2027?"}:::dec
    n8>"Analyst Agent"]:::ai
    n9["serpapi_request"]:::act
    n10>"Analyst Fallback"]:::ai
    n11["check_duplicate"]:::act
    n12[["Output Parser"]]:::code
    n13[("Check for duplicate valid")]:::store
    n14{"Not Duplicate?"}:::dec
    n15{"Deadline Exists?"}:::dec
    n16["Add event reminder"]:::act
    n17["Get Mobile Numbers"]:::act
    n18["Loop Over Items"]:::act
    n19["Append Valid"]:::act
    n20["Send Whatsapp Message"]:::act
    n21[("Insert row")]:::store
    n22["Append Rejected"]:::act
    n23["Merge"]:::act
    n24["Wait"]:::act
    n25["Resend failed message"]:::act
    n26>"Splitter Fallback"]:::ai
    n27>"Splitter Main"]:::ai
    n28>"Analyst Main"]:::ai
    n29[/"Notify User"/]:::sub
    n0 --> n1
    n1 -->|yes| n2
    n2 --> n3
    n2 --> n29
    n3 --> n4
    n4 --> n5
    n5 --> n6
    n6 --> n7
    n7 -->|yes| n8
    n7 -->|no| n23
    n8 --> n12
    n8 --> n24
    n9 -.-> n8
    n10 -.-> n8
    n11 -.-> n8
    n12 --> n13
    n13 --> n14
    n14 -->|yes| n15
    n14 -->|no| n23
    n15 -->|yes| n16
    n15 -->|no| n17
    n16 --> n17
    n17 --> n18
    n18 --> n19
    n18 --> n20
    n19 --> n21
    n20 --> n18
    n21 --> n4
    n22 --> n4
    n23 --> n22
    n24 --> n25
    n25 --> n4
    n26 -.-> n2
    n27 -.-> n2
    n28 -.-> n8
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

- E-04 'Telegram Trigger' carries a credential id from another instance; reselect it after import
- E-05 'Firecrawl Scrape' has no timeout
- E-04 'Analyst Fallback' carries a credential id from another instance; reselect it after import
- E-04 'Add event reminder' carries a credential id from another instance; reselect it after import
- E-04 'Get Mobile Numbers' carries a credential id from another instance; reselect it after import
- E-04 'Append Valid' carries a credential id from another instance; reselect it after import
- E-05 'Send Whatsapp Message' has no timeout
- E-04 'Append Rejected' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Telegram/Internship%20Informer.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
