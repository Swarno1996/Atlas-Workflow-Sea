# HR-focused automation pipeline with AI

HR Expert This workflow automates the process of handling job applications by extracting relevant information from submitted CVs, analyzing the candidate's qualifications against a predefined profile, and storing the results in a Google She

**Function:** Operations, HR and finance / hr and recruiting  
**Tool:** n8n  
**Trigger:** formTrigger  
**Apps:** Google Drive, Google Sheets  
**AI:** AI nodes, OpenAI  
**Credentials to create:** googleDriveOAuth2Api, googleSheetsOAuth2Api, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["On form submission"]):::trig
    n1["Extract from File"]:::act
    n2>"Qualifications"]:::ai
    n3>"Summarization Chain"]:::ai
    n4["Merge"]:::act
    n5["Profile Wanted"]:::act
    n6["Google Sheets"]:::act
    n7>"Structured Output Parser"]:::ai
    n8>"HR Expert"]:::ai
    n9>"Personal Data"]:::ai
    n10["Upload CV"]:::act
    n11>"OpenAI"]:::ai
    n4 --> n3
    n11 -.-> n2
    n11 -.-> n3
    n11 -.-> n8
    n11 -.-> n9
    n8 --> n6
    n9 --> n4
    n5 --> n8
    n2 --> n4
    n1 --> n2
    n1 --> n9
    n0 --> n1
    n0 --> n10
    n3 --> n5
    n7 -.-> n8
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

- E-04 'Google Sheets' carries a credential id from another instance; reselect it after import
- E-04 'Upload CV' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/AI%20Automated%20HR%20Workflow%20for%20CV%20Analysis%20and%20Candidate%20Evaluation.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
