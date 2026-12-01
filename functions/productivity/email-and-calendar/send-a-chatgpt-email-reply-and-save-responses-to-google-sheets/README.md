# Send a ChatGPT email reply and save responses to Google Sheets

Configuration If you decide to use your own spreadsheet, it is up to you to ensure all columns are present before running this workflow.

**Function:** Personal productivity / email and calendar  
**Tool:** n8n  
**Trigger:** gmailTrigger  
**Apps:** Gmail, Google Sheets, OpenAI  
**AI:** none  
**Credentials to create:** gmailOAuth2, googleSheetsOAuth2Api, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0["Generate reply"]:::act
    n1(["On email received"]):::trig
    n2{"Only continue for specific emails"}:::dec
    n3["Configure"]:::act
    n4["Send reply to recipient"]:::act
    n5["Generate UUID"]:::act
    n6["Thanks for your response!"]:::act
    n7[["Extract message content (advanced)"]]:::code
    n8{"If spreadsheet doesn't exist"}:::dec
    n9["Successfully created or updated row"]:::act
    n10["Create spreadsheet"]:::act
    n11[["Store spreadsheet ID"]]:::code
    n12["Paste data"]:::act
    n13{"If no sheet IDs"}:::dec
    n14["Create or update rows"]:::act
    n15[["Get data from Format data"]]:::code
    n16[["Get data from Format data node"]]:::code
    n17["Format data"]:::act
    n18["Send email reply"]:::act
    n19(["On feedback given"]):::trig
    n20["Send feedback for fine-tuned data"]:::act
    n21["Show HTML page"]:::act
    n22[["Get sheet IDs 1"]]:::code
    n23{"If no spreadsheet in configuration 2"}:::dec
    n24[["Store specific sheet IDs 2"]]:::code
    n25[["Get sheet IDs 2"]]:::code
    n26{"If no spreadsheet in configuration 1"}:::dec
    n27[["Store specific sheet IDs 1"]]:::code
    n28["Email template"]:::act
    n29["Record feedback"]:::act
    n30["Fallback route"]:::act
    n31["Identify trigger 2"]:::act
    n32["Identify trigger 1"]:::act
    n33["Do not send unfinished email reply"]:::act
    n34{"If reply is complete"}:::dec
    n35["Do not send email to this recipient"]:::act
    n36["Send reply to database"]:::act
    n37{"Determine which trigger ran"}:::dec
    n38{"Is text within token limit?"}:::dec
    n39["Do nothing"]:::act
    n3 --> n37
    n17 --> n26
    n5 --> n7
    n28 --> n4
    n0 --> n36
    n0 --> n34
    n21 --> n23
    n13 -->|yes| n10
    n13 -->|no| n15
    n29 --> n6
    n22 --> n13
    n25 --> n20
    n18 --> n28
    n1 --> n32
    n19 --> n31
    n10 --> n11
    n32 --> n3
    n31 --> n3
    n34 -->|yes| n18
    n34 -->|no| n33
    n11 --> n16
    n14 --> n8
    n36 --> n17
    n6 --> n21
    n37 -->|other| n2
    n37 -->|other| n29
    n37 -->|other| n30
    n15 --> n14
    n38 -->|yes| n0
    n38 -->|no| n39
    n27 --> n13
    n24 --> n20
    n8 -->|yes| n10
    n8 -->|no| n9
    n16 --> n12
    n2 -->|yes| n5
    n2 -->|no| n35
    n7 --> n38
    n26 -->|yes| n22
    n26 -->|no| n27
    n23 -->|yes| n25
    n23 -->|no| n24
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

- E-04 'Generate reply' carries a credential id from another instance; reselect it after import
- E-04 'On email received' carries a credential id from another instance; reselect it after import
- E-04 'Send reply to recipient' carries a credential id from another instance; reselect it after import
- E-04 'Create spreadsheet' carries a credential id from another instance; reselect it after import
- E-04 'Paste data' carries a credential id from another instance; reselect it after import
- E-04 'Create or update rows' carries a credential id from another instance; reselect it after import
- E-06 webhook 'On feedback given' has no authentication; add header auth or verify a signature in code
- E-04 'Send feedback for fine-tuned data' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Gmail_and_Email_Automation/Send%20a%20ChatGPT%20email%20reply%20and%20save%20responses%20to%20Google%20Sheets.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
