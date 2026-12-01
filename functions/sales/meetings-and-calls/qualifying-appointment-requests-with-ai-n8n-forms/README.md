# Qualifying Appointment Requests with AI & n8n Forms

Uses AI to qualify and process appointment requests submitted through n8n Forms.

**Function:** Sales / meetings and calls  
**Tool:** n8n  
**Trigger:** formTrigger  
**Apps:** Gmail, Google Calendar  
**AI:** AI nodes, OpenAI  
**Credentials to create:** gmailOAuth2, googleCalendarOAuth2Api, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["n8n Form Trigger"]):::trig
    n1["Form End"]:::act
    n2["Enter Date & Time"]:::act
    n3["Get Form Values"]:::act
    n4["Terms & Conditions"]:::act
    n5>"OpenAI Chat Model"]:::ai
    n6{"Has Accepted?"}:::dec
    n7["Send Receipt"]:::act
    n8["Wait for Approval"]:::act
    n9{"Has Approval?"}:::dec
    n10>"OpenAI Chat Model1"]:::ai
    n11["Create Appointment"]:::act
    n12["Send Rejection"]:::act
    n13["Decline"]:::act
    n14["Decline1"]:::act
    n15[/"Trigger Approval Process"/]:::sub
    n16(["Execute Workflow Trigger"]):::trig
    n17>"Summarise Enquiry"]:::ai
    n18>"Enquiry Classifier"]:::ai
    n7 --> n1
    n6 -->|yes| n2
    n6 -->|no| n14
    n9 -->|yes| n11
    n9 -->|no| n12
    n3 --> n15
    n0 --> n18
    n2 --> n3
    n5 -.-> n18
    n17 --> n8
    n8 --> n9
    n18 --> n4
    n18 --> n13
    n10 -.-> n17
    n4 --> n6
    n16 --> n17
    n15 --> n7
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
- E-04 'Send Receipt' carries a credential id from another instance; reselect it after import
- E-04 'Wait for Approval' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat Model1' carries a credential id from another instance; reselect it after import
- E-04 'Create Appointment' carries a credential id from another instance; reselect it after import
- E-04 'Send Rejection' carries a credential id from another instance; reselect it after import
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Forms_and_Surveys/Qualifying%20Appointment%20Requests%20with%20AI%20%26%20n8n%20Forms.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
