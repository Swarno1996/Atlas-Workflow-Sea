# HR Job Posting and Evaluation with AI

Grab User Details and Update in Airtable Download the CV and get the job description and requirements.

**Function:** Operations, HR and finance / hr and recruiting  
**Tool:** n8n  
**Trigger:** formTrigger  
**Apps:** Airtable, EmailSend, Google Calendar, Google Drive  
**AI:** AI nodes, OpenAI  
**Credentials to create:** airtableTokenApi, googleCalendarOAuth2Api, googleDriveOAuth2Api, openAiApi, smtp  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["On form submission"]):::trig
    n1["Airtable"]:::act
    n2["Upload CV to google drive"]:::act
    n3["applicant details"]:::act
    n4["download CV"]:::act
    n5["Extract from File"]:::act
    n6>"AI Agent"]:::ai
    n7>"OpenAI Chat Model"]:::ai
    n8["Airtable1"]:::act
    n9>"Structured Output Parser"]:::ai
    n10{"shortlisted?"}:::dec
    n11["Rejected"]:::act
    n12["Potential Hire"]:::act
    n13["Airtable2"]:::act
    n14>"generate questionnaires"]:::ai
    n15["questionnaires"]:::act
    n16["update questionnaires"]:::act
    n17["job_posting"]:::act
    n18["candidate_insights"]:::act
    n19>"Personalize email"]:::ai
    n20["Edit Fields"]:::act
    n21["Send Email"]:::act
    n22>"Book Meeting"]:::ai
    n23["Google Calendar"]:::act
    n24["update phone meeting time"]:::act
    n25>"Screening Questions"]:::ai
    n26["job_posting1"]:::act
    n27["candidate_insights1"]:::act
    n28["screening questions"]:::act
    n29["Edit Fields1"]:::act
    n6 --> n10
    n1 --> n4
    n8 -.-> n6
    n13 -.-> n14
    n21 --> n22
    n20 --> n21
    n4 --> n5
    n17 -.-> n19
    n22 --> n24
    n29 --> n28
    n26 -.-> n25
    n10 -->|yes| n12
    n10 -->|no| n11
    n12 --> n14
    n15 --> n16
    n23 -.-> n22
    n5 --> n6
    n7 -.-> n6
    n19 --> n20
    n3 --> n1
    n0 --> n2
    n18 -.-> n19
    n25 --> n29
    n27 -.-> n25
    n16 --> n19
    n14 --> n15
    n9 -.-> n6
    n2 --> n3
    n24 --> n25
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

- E-04 'Airtable' carries a credential id from another instance; reselect it after import
- E-04 'Upload CV to google drive' carries a credential id from another instance; reselect it after import
- E-04 'download CV' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat Model' carries a credential id from another instance; reselect it after import
- E-04 'Airtable1' carries a credential id from another instance; reselect it after import
- E-04 'Rejected' carries a credential id from another instance; reselect it after import
- E-04 'Potential Hire' carries a credential id from another instance; reselect it after import
- E-04 'Airtable2' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/HR_and_Recruitment/HR%20Job%20Posting%20and%20Evaluation%20with%20AI.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
