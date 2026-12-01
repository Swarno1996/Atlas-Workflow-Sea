# Extract data from resume and create PDF with Gotenberg

This workflow extracts structured data from resumes using AI, converts it into HTML, and then generates a well-formatted PDF using Gotenberg.

**Function:** Operations, HR and finance / hr and recruiting  
**Tool:** n8n  
**Trigger:** telegramTrigger  
**Apps:** Telegram  
**AI:** AI nodes, OpenAI  
**Credentials to create:** openAiApi, telegramApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0>"OpenAI Chat Model"]:::ai
    n1[["Convert education to HTML"]]:::code
    n2>"Auto-fixing Output Parser"]:::ai
    n3>"OpenAI Chat Model1"]:::ai
    n4>"Structured Output Parser"]:::ai
    n5[["Convert employment history to HTML"]]:::code
    n6[["Convert projects to HTML"]]:::code
    n7[["Convert volunteering to HTML"]]:::code
    n8(["Telegram trigger"]):::trig
    n9{"Auth"}:::dec
    n10["No operation (unauthorized)"]:::act
    n11{"Check if start message"}:::dec
    n12["No operation (start message)"]:::act
    n13["Get file"]:::act
    n14["Extract text from PDF"]:::act
    n15["Set parsed fileds"]:::act
    n16["Personal info"]:::act
    n17["Technologies"]:::act
    n18["Employment history"]:::act
    n19["Education"]:::act
    n20["Projects"]:::act
    n21["Volunteering"]:::act
    n22["Merge education and employment history"]:::act
    n23["Merge projects and volunteering"]:::act
    n24["Merge personal info and technologies"]:::act
    n25["Merge all"]:::act
    n26["Set final data"]:::act
    n27[["Convert raw to base64"]]:::code
    n28["Convert to HTML"]:::act
    n29["Generate plain PDF doc"]:::act
    n30["Send PDF to the user"]:::act
    n31>"Parse resume data"]:::ai
    n32["Merge other data"]:::act
    n9 -->|yes| n11
    n9 -->|no| n10
    n13 --> n14
    n20 --> n23
    n19 --> n22
    n25 --> n26
    n17 --> n24
    n21 --> n23
    n16 --> n24
    n26 --> n27
    n28 --> n29
    n32 --> n25
    n8 --> n9
    n0 -.-> n31
    n31 --> n15
    n15 --> n5
    n15 --> n1
    n15 --> n6
    n15 --> n16
    n15 --> n7
    n15 --> n17
    n18 --> n22
    n3 -.-> n2
    n27 --> n28
    n14 --> n31
    n11 -->|yes| n13
    n11 -->|no| n12
    n29 --> n30
    n6 --> n20
    n4 -.-> n2
    n2 -.-> n31
    n1 --> n19
    n7 --> n21
    n23 --> n32
    n5 --> n18
    n24 --> n25
    n22 --> n32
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
- E-04 'Telegram trigger' carries a credential id from another instance; reselect it after import
- E-04 'Get file' carries a credential id from another instance; reselect it after import
- E-05 'Generate plain PDF doc' has neither retry nor an error path
- E-05 'Generate plain PDF doc' has no timeout
- E-04 'Send PDF to the user' carries a credential id from another instance; reselect it after import
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/PDF_and_Document_Processing/Extract%20data%20from%20resume%20and%20create%20PDF%20with%20Gotenberg.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
