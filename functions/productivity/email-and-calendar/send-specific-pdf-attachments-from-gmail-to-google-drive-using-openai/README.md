# Send specific PDF attachments from Gmail to Google Drive using OpenAI

Send specific PDF attachments from Gmail to Google Drive using OpenAI DISCLAIMER: You may have varying success when using this workflow so be prepared to validate the correctness of OpenAI's results.

**Function:** Personal productivity / email and calendar  
**Tool:** n8n  
**Trigger:** gmailTrigger  
**Apps:** Gmail, Google Drive, OpenAI, ReadPDF  
**AI:** none  
**Credentials to create:** gmailOAuth2, googleDriveOAuth2Api, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0["Read PDF"]:::act
    n1["Configure"]:::act
    n2{"Is PDF"}:::dec
    n3["Not a PDF"]:::act
    n4{"Is matched"}:::dec
    n5["This is a matched PDF"]:::act
    n6["This is not a matched PDF"]:::act
    n7[["Iterate over email attachments"]]:::code
    n8["OpenAI matches PDF textual content"]:::act
    n9["Merge"]:::act
    n10["Upload file to folder"]:::act
    n11(["On email received"]):::trig
    n12["Ignore large PDFs"]:::act
    n13{"Is text within token limit?"}:::dec
    n14{"Has attachments?"}:::dec
    n15["There are no attachments"]:::act
    n9 --> n4
    n2 -->|yes| n0
    n2 -->|no| n3
    n0 --> n13
    n1 --> n14
    n4 -->|yes| n5
    n4 -->|no| n6
    n14 -->|yes| n7
    n14 -->|no| n15
    n11 --> n1
    n5 --> n10
    n13 -->|yes| n8
    n13 -->|yes| n9
    n13 -->|no| n12
    n7 --> n2
    n8 --> n9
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

- E-04 'OpenAI matches PDF textual content' carries a credential id from another instance; reselect it after import
- E-04 'Upload file to folder' carries a credential id from another instance; reselect it after import
- E-04 'On email received' carries a credential id from another instance; reselect it after import
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Gmail_and_Email_Automation/Send%20specific%20PDF%20attachments%20from%20Gmail%20to%20Google%20Drive%20using%20OpenAI.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
