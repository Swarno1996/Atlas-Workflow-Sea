# Handling Job Application Submissions with AI and n8n Forms

This workflow automates the handling of job application submissions by extracting information from resumes (PDFs) using AI, parsing it into a structured format, and potentially storing it in Airtable.

**Function:** Operations, HR and finance / hr and recruiting  
**Tool:** n8n  
**Trigger:** formTrigger  
**Apps:** Airtable  
**AI:** AI nodes, OpenAI  
**Credentials to create:** airtableTokenApi, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0["Extract from File"]:::act
    n1>"OpenAI Chat Model1"]:::ai
    n2>"Structured Output Parser"]:::ai
    n3>"OpenAI Chat Model2"]:::ai
    n4(["Step 1 of 2 - Upload CV"]):::trig
    n5["Save to Airtable"]:::act
    n6>"Classify Document"]:::ai
    n7["Upload File to Record"]:::act
    n8["Form Success"]:::act
    n9["Save to Airtable1"]:::act
    n10(["Step 2 of 2 - Application Form"]):::trig
    n11>"Application Suitability Agent"]:::ai
    n12["File Upload Retry"]:::act
    n13["Redirect To Step 2 of 2"]:::act
    n14["Submission Success"]:::act
    n5 --> n7
    n6 --> n11
    n6 --> n12
    n0 --> n6
    n12 --> n0
    n9 --> n8
    n9 --> n8
    n1 -.-> n11
    n3 -.-> n6
    n14 --> n13
    n7 --> n14
    n4 --> n0
    n2 -.-> n11
    n11 --> n5
    n10 --> n9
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

- E-04 'OpenAI Chat Model1' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat Model2' carries a credential id from another instance; reselect it after import
- E-04 'Save to Airtable' carries a credential id from another instance; reselect it after import
- E-04 'Upload File to Record' carries a credential id from another instance; reselect it after import
- E-05 'Upload File to Record' has neither retry nor an error path
- E-05 'Upload File to Record' has no timeout
- E-04 'Save to Airtable1' carries a credential id from another instance; reselect it after import
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Airtable/Handling%20Job%20Application%20Submissions%20with%20AI%20and%20n8n%20Forms.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
