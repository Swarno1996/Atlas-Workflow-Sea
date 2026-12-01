# Actioning Your Meeting Next Steps using Transcripts and AI

Actioning Your Meeting Next Steps using Transcripts and AI. See the sticky notes in the workflow for setup.

**Function:** Operations, HR and finance / internal ops  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** Google Calendar, Google Drive  
**AI:** AI nodes, OpenAI  
**Credentials to create:** googleCalendarOAuth2Api, googleDriveOAuth2Api, googleOAuth2Api, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0>"OpenAI Chat Model1"]:::ai
    n1["Get Meeting ConferenceRecords"]:::act
    n2["Get Meeting Transcript Location"]:::act
    n3["Get Transcript File"]:::act
    n4(["When clicking Test workflow"]):::trig
    n5["PDF Loader"]:::act
    n6["Get Calendar Event"]:::act
    n7>"Structured Output Parser"]:::ai
    n8(["Execute Workflow Trigger"]):::trig
    n9["Response"]:::act
    n10["Edit Fields"]:::act
    n11["Fallback Response"]:::act
    n12{"Actions Router"}:::dec
    n13["Get Attendees"]:::act
    n14["Attendees List"]:::act
    n15["Add Attendee to Invite"]:::act
    n16["Create Calendar Event1"]:::act
    n17>"Schedule Meeting"]:::ai
    n18>"AI Agent"]:::ai
    n5 --> n18
    n10 --> n12
    n13 --> n14
    n12 -->|meetings.create| n16
    n12 -->|other| n11
    n14 --> n15
    n17 -.-> n18
    n6 --> n1
    n0 -.-> n18
    n3 --> n5
    n15 --> n9
    n16 --> n13
    n8 --> n10
    n7 -.-> n18
    n1 --> n2
    n4 --> n6
    n2 --> n3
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
- E-04 'Get Meeting ConferenceRecords' carries a credential id from another instance; reselect it after import
- E-05 'Get Meeting ConferenceRecords' has neither retry nor an error path
- E-05 'Get Meeting ConferenceRecords' has no timeout
- E-04 'Get Meeting Transcript Location' carries a credential id from another instance; reselect it after import
- E-05 'Get Meeting Transcript Location' has neither retry nor an error path
- E-05 'Get Meeting Transcript Location' has no timeout
- E-04 'Get Transcript File' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/Actioning%20Your%20Meeting%20Next%20Steps%20using%20Transcripts%20and%20AI.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
