# Automate Pinterest Analysis & AI-Powered Content Suggestions

Analyzes Pinterest data and provides AI-powered content suggestions.

**Function:** Marketing / social media  
**Tool:** n8n  
**Trigger:** scheduleTrigger  
**Apps:** Airtable, Gmail  
**AI:** AI nodes, OpenAI  
**Credentials to create:** airtableTokenApi, gmailOAuth2, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0>"OpenAI Chat Model"]:::ai
    n1["Airtable2"]:::act
    n2>"OpenAI Chat Model1"]:::ai
    n3(["8:00am Morning Scheduled Trigger"]):::trig
    n4["Pull List of Pinterest Pins From Account"]:::act
    n5[["Update Data Field To Include Organic"]]:::code
    n6["Create Record Within Pinterest Data Table"]:::act
    n7>"Pinterest Analysis AI Agent"]:::ai
    n8>"Pinterest Data Analysis Summary LLM"]:::ai
    n9["Send Marketing Trends & Pinterest Analysis To Marketing Manager"]:::act
    n1 -.-> n7
    n0 -.-> n7
    n2 -.-> n8
    n7 --> n8
    n3 --> n4
    n8 --> n9
    n5 --> n6
    n5 --> n7
    n4 --> n5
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
- E-04 'Airtable2' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat Model1' carries a credential id from another instance; reselect it after import
- E-05 'Pull List of Pinterest Pins From Account' has neither retry nor an error path
- E-05 'Pull List of Pinterest Pins From Account' has no timeout
- E-04 'Create Record Within Pinterest Data Table' carries a credential id from another instance; reselect it after import
- E-04 'Send Marketing Trends & Pinterest Analysis To Marketing Manager' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Other_Integrations_and_Use_Cases/Automate%20Pinterest%20Analysis%20%26%20AI-Powered%20Content%20Suggestions%20With%20Pinterest%20API.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
