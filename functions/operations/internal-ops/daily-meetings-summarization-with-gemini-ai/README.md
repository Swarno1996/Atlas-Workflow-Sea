# Daily meetings summarization with Gemini AI

Gemini Flash model a base Send the response from AI back to slack channel Trigger the task daily, receive the meetings data, process the data and return response for sending No memory assigned to the model since the model is running one tas

**Function:** Operations, HR and finance / internal ops  
**Tool:** n8n  
**Trigger:** scheduleTrigger  
**Apps:** Google Calendar, Slack  
**AI:** AI nodes, Google Gemini  
**Credentials to create:** googleCalendarOAuth2Api, googlePalmApi, slackApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0["Send response back to slack channel"]:::act
    n1["Google Calendar - Get Events"]:::act
    n2>"Calendar AI Agent"]:::ai
    n3(["Schedule Trigger"]):::trig
    n4>"Google Gemini Chat Model"]:::ai
    n3 --> n2
    n2 --> n0
    n4 -.-> n2
    n1 -.-> n2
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

- E-04 'Send response back to slack channel' carries a credential id from another instance; reselect it after import
- E-04 'Google Calendar - Get Events' carries a credential id from another instance; reselect it after import
- E-04 'Google Gemini Chat Model' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/Daily%20meetings%20summarization%20with%20Gemini%20AI.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
