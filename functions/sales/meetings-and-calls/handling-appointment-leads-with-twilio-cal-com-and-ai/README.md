# Handling Appointment Leads with Twilio, Cal.com and AI

Manages appointment scheduling and follow-ups using Twilio and Cal.com.

**Function:** Sales / meetings and calls  
**Tool:** n8n  
**Trigger:** twilioTrigger  
**Apps:** Airtable, Twilio  
**AI:** AI nodes, OpenAI  
**Credentials to create:** airtableTokenApi, calApi, httpHeaderAuth, openAiApi, twilioApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Twilio Trigger"]):::trig
    n1>"OpenAI Chat Model1"]:::ai
    n2["Find Follow-Up Candidates"]:::act
    n3["Send Follow Up Message"]:::act
    n4["Update Follow-Up Count and Date"]:::act
    n5["Create/Update Session"]:::act
    n6["Get Existing Chat Session"]:::act
    n7(["Every 24hrs"]):::trig
    n8["Send Reply"]:::act
    n9["Send Confirmation"]:::act
    n10["User Request STOP"]:::act
    n11{"Check For Command Words"}:::dec
    n12>"Structured Output Parser"]:::ai
    n13>"Auto-fixing Output Parser"]:::ai
    n14>"OpenAI Chat Model2"]:::ai
    n15>"Generate Follow Up Message"]:::ai
    n16>"OpenAI Chat Model3"]:::ai
    n17>"Get Availability"]:::ai
    n18>"Get Existing Booking"]:::ai
    n19>"Find Existing Booking"]:::ai
    n20>"Reschedule Booking"]:::ai
    n21>"Cancel Booking"]:::ai
    n22>"Create a Booking"]:::ai
    n23>"Appointment Scheduling Agent1"]:::ai
    n7 --> n2
    n21 -.-> n23
    n0 --> n11
    n22 -.-> n23
    n17 -.-> n23
    n10 --> n9
    n1 -.-> n15
    n14 -.-> n13
    n16 -.-> n23
    n20 -.-> n23
    n18 -.-> n23
    n5 --> n8
    n19 -.-> n23
    n11 -->|STOP| n10
    n11 -->|other| n6
    n12 -.-> n13
    n13 -.-> n23
    n2 --> n15
    n6 --> n23
    n15 --> n4
    n23 --> n5
    n4 --> n3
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

- E-04 'Twilio Trigger' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat Model1' carries a credential id from another instance; reselect it after import
- E-04 'Find Follow-Up Candidates' carries a credential id from another instance; reselect it after import
- E-04 'Send Follow Up Message' carries a credential id from another instance; reselect it after import
- E-04 'Update Follow-Up Count and Date' carries a credential id from another instance; reselect it after import
- E-04 'Create/Update Session' carries a credential id from another instance; reselect it after import
- E-04 'Get Existing Chat Session' carries a credential id from another instance; reselect it after import
- E-04 'Send Reply' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Other_Integrations_and_Use_Cases/Handling%20Appointment%20Leads%20and%20Follow-up%20With%20Twilio%2C%20Cal.com%20and%20AI.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
