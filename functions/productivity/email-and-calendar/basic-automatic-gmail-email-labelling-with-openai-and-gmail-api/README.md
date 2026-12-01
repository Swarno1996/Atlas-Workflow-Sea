# Basic Automatic Gmail Email Labelling with OpenAI and Gmail API

Uses OpenAI and Gmail API to trigger on new emails, analyze content, and assign or create labels automatically. Helps categorize emails efficiently using AI.

**Function:** Personal productivity / email and calendar  
**Tool:** n8n  
**Trigger:** gmailTrigger  
**Apps:** Gmail  
**AI:** AI nodes, OpenAI  
**Credentials to create:** gmailOAuth2, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Gmail Trigger"]):::trig
    n1>"OpenAI Chat Model1"]:::ai
    n2["Gmail - read labels"]:::act
    n3["Gmail - get message"]:::act
    n4["Gmail - add label to message"]:::act
    n5["Gmail - create label"]:::act
    n6>"Gmail labelling agent"]:::ai
    n7>"Window Buffer Memory"]:::ai
    n8["Wait"]:::act
    n8 --> n6
    n0 --> n8
    n1 -.-> n6
    n3 -.-> n6
    n2 -.-> n6
    n5 -.-> n6
    n7 -.-> n6
    n4 -.-> n6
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

- E-04 'Gmail Trigger' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat Model1' carries a credential id from another instance; reselect it after import
- E-04 'Gmail - read labels' carries a credential id from another instance; reselect it after import
- E-04 'Gmail - get message' carries a credential id from another instance; reselect it after import
- E-04 'Gmail - add label to message' carries a credential id from another instance; reselect it after import
- E-04 'Gmail - create label' carries a credential id from another instance; reselect it after import
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Gmail_and_Email_Automation/Basic%20Automatic%20Gmail%20Email%20Labelling%20with%20OpenAI%20and%20Gmail%20API.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
