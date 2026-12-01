# AI Agent : Google calendar assistant using OpenAI

AI Agent : Google calendar assistant using OpenAI. See the sticky notes in the workflow for setup.

**Function:** Personal productivity / email and calendar  
**Tool:** n8n  
**Trigger:** chatTrigger  
**Apps:** Google Calendar  
**AI:** AI nodes, OpenAI  
**Credentials to create:** googleCalendarOAuth2Api, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When chat message received"]):::trig
    n1>"OpenAI Chat Model"]:::ai
    n2>"Window Buffer Memory"]:::ai
    n3["Google Calendar - Get Events"]:::act
    n4["Google Calendar - Create events"]:::act
    n5>"Calendar AI Agent"]:::ai
    n1 -.-> n5
    n2 -.-> n5
    n0 --> n5
    n3 -.-> n5
    n4 -.-> n5
    classDef trig fill:#efe5cf,stroke:#2a2018,color:#2a2018
    classDef dec fill:#fff8e8,stroke:#9a2a1c,color:#2a2018
    classDef code fill:#e6efe9,stroke:#2f5d50,color:#1d332c
    classDef store fill:#e9e4f2,stroke:#4b3d78,color:#2a2240
    classDef sub fill:#e3edf5,stroke:#2b4f6e,color:#1c3247
    classDef ai fill:#f6e7e1,stroke:#9a2a1c,color:#3d1a12
    classDef act fill:#ffffff,stroke:#6b5f50,color:#2a2018
```

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/AI%20Agent%20_%20Google%20calendar%20assistant%20using%20OpenAI.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
