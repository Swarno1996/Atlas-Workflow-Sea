# GTM-10 Meeting prep brief

Thirty to ninety minutes before an external meeting, the rep gets a short brief built from CRM facts. The model writes only from the facts it is given.

**Function:** Sales / meetings and calls  
**Tool:** n8n  
**Trigger:** scheduleTrigger  
**Apps:** Google Calendar, Slack  
**AI:** AI nodes, OpenAI  
**Credentials to create:** googleCalendarOAuth2Api, hubspotAppToken, openAiApi, slackApi  
**Checked:** unit and e2e

```mermaid
flowchart LR
    n0(["Every 30 minutes on weekdays"]):::trig
    n1["Config"]:::act
    n2["Upcoming meetings"]:::act
    n3[["External attendees"]]:::code
    n4["Only new attendees"]:::act
    n5["Find contact in CRM"]:::act
    n6[["Build context"]]:::code
    n7>"Write brief"]:::ai
    n8>"Model"]:::ai
    n9>"Brief schema"]:::ai
    n10[["Format for Slack"]]:::code
    n11["Send brief"]:::act
    n8 -.-> n7
    n9 -.-> n7
    n0 --> n1
    n1 --> n2
    n2 --> n3
    n3 --> n4
    n4 --> n5
    n5 --> n6
    n6 --> n7
    n7 --> n10
    n10 --> n11
    classDef trig fill:#efe5cf,stroke:#2a2018,color:#2a2018
    classDef dec fill:#fff8e8,stroke:#9a2a1c,color:#2a2018
    classDef code fill:#e6efe9,stroke:#2f5d50,color:#1d332c
    classDef store fill:#e9e4f2,stroke:#4b3d78,color:#2a2240
    classDef sub fill:#e3edf5,stroke:#2b4f6e,color:#1c3247
    classDef ai fill:#f6e7e1,stroke:#9a2a1c,color:#3d1a12
    classDef act fill:#ffffff,stroke:#6b5f50,color:#2a2018
```

## Credit

GTM-Atlas (MIT), built and tested with fixtures and an n8n end to end run. Original: https://github.com/Swarno1996/GTM-Atlas/tree/main/flows/gtm-10-meeting-prep-brief

License: MIT. Changes here: credential ids, pinned data and instance ids removed; nothing else.
