# AI Agent for project management and meetings with Airtable and Fireflies

This workflow uses an AI agent to automate project management tasks and meeting follow-ups by analyzing call transcripts from Fireflies. It creates tasks in Airtable and notifies clients about their tasks.

**Function:** Operations, HR and finance / internal ops  
**Tool:** n8n  
**Trigger:** executeWorkflowTrigger  
**Apps:** Airtable, Gmail, Google Calendar  
**AI:** AI nodes, OpenAI  
**Credentials to create:** airtableTokenApi, gmailOAuth2, googleCalendarOAuth2Api, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0>"AI Agent"]:::ai
    n1>"OpenAI Chat Model"]:::ai
    n2>"Create Tasks"]:::ai
    n3["Notify Client About Tasks"]:::act
    n4(["Execute Workflow Trigger"]):::trig
    n5["Split Out"]:::act
    n6["Create Task"]:::act
    n7["Create Event"]:::act
    n8(["Webhook"]):::trig
    n9["Get Meeting Content"]:::act
    n8 --> n9
    n5 --> n6
    n7 -.-> n0
    n2 -.-> n0
    n1 -.-> n0
    n9 --> n0
    n4 --> n5
    n3 -.-> n0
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
- E-04 'Notify Client About Tasks' carries a credential id from another instance; reselect it after import
- E-04 'Create Task' carries a credential id from another instance; reselect it after import
- E-04 'Create Event' carries a credential id from another instance; reselect it after import
- E-06 webhook 'Webhook' has no authentication; add header auth or verify a signature in code
- E-05 'Get Meeting Content' has neither retry nor an error path
- E-05 'Get Meeting Content' has no timeout
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Airtable/AI%20Agent%20for%20project%20management%20and%20meetings%20with%20Airtable%20and%20Fireflies.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
