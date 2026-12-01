# Zoom AI Meeting Assistant

Creates meeting summaries, ClickUp tasks, and schedules follow-ups from Zoom meetings.

**Function:** Sales / meetings and calls  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** ClickUp, EmailSend, MicrosoftOutlook, Zoom  
**AI:** AI nodes, OpenAI  
**Credentials to create:** clickUpOAuth2Api, microsoftOutlookOAuth2Api, openAiApi, smtp, zoomOAuth2Api  
**Checked:** lint and import

```mermaid
flowchart LR
    n0>"OpenAI Chat Model"]:::ai
    n1(["When clicking ‘Test workflow’"]):::trig
    n2["No Recording/Transcript available"]:::act
    n3["Zoom: Get data of last meeting"]:::act
    n4["Filter transcript URL"]:::act
    n5["Filter: Only 1 item"]:::act
    n6["Zoom: Get transcript file"]:::act
    n7["Extract text from transcript file"]:::act
    n8["Format transcript text"]:::act
    n9["Zoom: Get participants data"]:::act
    n10>"Create meeting summary"]:::ai
    n11["Sort for mail delivery"]:::act
    n12[["Format to html"]]:::code
    n13["Send meeting summary"]:::act
    n14>"Create tasks"]:::ai
    n15>"Create tasks and follow-up call"]:::ai
    n16["Create follow-up call"]:::act
    n17["Filter: Last 24 hours"]:::act
    n18(["Execute Workflow Trigger"]):::trig
    n19["Split Out"]:::act
    n20["ClickUp"]:::act
    n21["Zoom: Get transcripts data"]:::act
    n19 --> n20
    n14 -.-> n15
    n12 --> n13
    n0 -.-> n15
    n5 --> n5
    n5 --> n6
    n16 -.-> n15
    n4 --> n5
    n17 --> n21
    n10 --> n11
    n10 --> n15
    n8 --> n9
    n11 --> n12
    n18 --> n19
    n6 --> n7
    n21 --> n4
    n21 --> n2
    n9 --> n10
    n3 --> n17
    n7 --> n8
    n1 --> n3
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
- E-04 'Zoom: Get data of last meeting' carries a credential id from another instance; reselect it after import
- E-04 'Zoom: Get transcript file' carries a credential id from another instance; reselect it after import
- E-05 'Zoom: Get transcript file' has neither retry nor an error path
- E-05 'Zoom: Get transcript file' has no timeout
- E-04 'Zoom: Get participants data' carries a credential id from another instance; reselect it after import
- E-05 'Zoom: Get participants data' has neither retry nor an error path
- E-05 'Zoom: Get participants data' has no timeout

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Other_Integrations_and_Use_Cases/Zoom%20AI%20Meeting%20Assistant%20creates%20mail%20summary%2C%20ClickUp%20tasks%20and%20follow-up%20call.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
