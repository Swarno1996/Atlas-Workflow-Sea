# Social Media Analysis and Automated Email Generation

Analyzes social media data and generates automated email reports.

**Function:** Marketing / social media  
**Tool:** n8n  
**Trigger:** googleSheetsTrigger  
**Apps:** EmailSend, Google Sheets  
**AI:** AI nodes, OpenAI  
**Credentials to create:** googleSheetsOAuth2Api, googleSheetsTriggerOAuth2Api, httpHeaderAuth, openAiApi, smtp  
**Checked:** lint and import

```mermaid
flowchart LR
    n0["Set your company's variables"]:::act
    n1["Get linkedin Posts"]:::act
    n2["Get twitter ID"]:::act
    n3["Get tweets"]:::act
    n4[["Extract and limit Linkedin"]]:::code
    n5[["Exract and limit X"]]:::code
    n6>"OpenAI Chat Model"]:::ai
    n7>"Structured Output Parser"]:::ai
    n8>"Generate Subject and cover letter based on match"]:::ai
    n9["Send Cover letter and CC me"]:::act
    n10(["Google Sheets Trigger"]):::trig
    n11["Google Sheets"]:::act
    n12{"If"}:::dec
    n12 -->|yes| n0
    n3 --> n5
    n2 --> n3
    n6 -.-> n8
    n5 --> n1
    n1 --> n4
    n10 --> n12
    n7 -.-> n8
    n4 --> n8
    n9 --> n11
    n0 --> n2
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

- E-04 'Get linkedin Posts' carries a credential id from another instance; reselect it after import
- E-05 'Get linkedin Posts' has neither retry nor an error path
- E-05 'Get linkedin Posts' has no timeout
- E-04 'Get twitter ID' carries a credential id from another instance; reselect it after import
- E-05 'Get twitter ID' has neither retry nor an error path
- E-05 'Get twitter ID' has no timeout
- E-04 'Get tweets' carries a credential id from another instance; reselect it after import
- E-05 'Get tweets' has neither retry nor an error path

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Instagram_Twitter_Social_Media/Social%20Media%20Analysis%20and%20Automated%20Email%20Generation.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
