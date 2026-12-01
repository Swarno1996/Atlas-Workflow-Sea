# Screen Applicants With AI, notify HR and save them in a Google Sheet

Automates the screening of job applicants using AI, notifies HR of qualified candidates, and saves applicant data into a Google Sheet.

**Function:** Operations, HR and finance / hr and recruiting  
**Tool:** n8n  
**Trigger:** formTrigger  
**Apps:** Gmail, Google Sheets  
**AI:** AI nodes, Google Gemini  
**Credentials to create:** gmailOAuth2, googlePalmApi, googleSheetsOAuth2Api  
**Checked:** lint and import

```mermaid
flowchart LR
    n0>"Google Gemini Chat Model"]:::ai
    n1["Confirmation of CV Submission"]:::act
    n2["Inform HR New CV Received"]:::act
    n3>"Using AI Analysis & Rating"]:::ai
    n4["Convert Binary to Json"]:::act
    n5(["Application Form"]):::trig
    n6["Candidate Lists"]:::act
    n6 --> n2
    n5 --> n4
    n4 --> n3
    n0 -.-> n3
    n2 --> n1
    n3 --> n6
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

- E-04 'Google Gemini Chat Model' carries a credential id from another instance; reselect it after import
- E-04 'Confirmation of CV Submission' carries a credential id from another instance; reselect it after import
- E-04 'Inform HR New CV Received' carries a credential id from another instance; reselect it after import
- E-04 'Candidate Lists' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Google_Drive_and_Google_Sheets/Screen%20Applicants%20With%20AI%2C%20notify%20HR%20and%20save%20them%20in%20a%20Google%20Sheet.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
