# Use AI to organize your Todoist Inbox

Automatically organizes tasks in Todoist using AI.

**Function:** Personal productivity / messaging and notes  
**Tool:** n8n  
**Trigger:** scheduleTrigger  
**Apps:** Todoist  
**AI:** AI nodes  
**Credentials to create:** openAiApi, todoistApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0["Update priority in todoist"]:::act
    n1(["Schedule Trigger"]):::trig
    n2["Get inbox tasks"]:::act
    n3["Your Projects"]:::act
    n4>"Categorize"]:::ai
    n5["If task is not a subtask"]:::act
    n6["If other or ai hallucinates"]:::act
    n4 --> n6
    n3 --> n2
    n2 --> n5
    n1 --> n3
    n5 --> n4
    n6 --> n0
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

- E-04 'Update priority in todoist' carries a credential id from another instance; reselect it after import
- E-04 'Get inbox tasks' carries a credential id from another instance; reselect it after import
- E-04 'Categorize' carries a credential id from another instance; reselect it after import
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Other_Integrations_and_Use_Cases/Use%20AI%20to%20organize%20your%20Todoist%20Inbox.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
