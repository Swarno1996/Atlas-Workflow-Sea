# Classify new bugs in Linear with OpenAI's GPT-4

Automatically classifies and routes new bug reports in Linear using AI.

**Function:** Product / product feedback  
**Tool:** n8n  
**Trigger:** linearTrigger  
**Apps:** Linear, Slack  
**AI:** AI nodes  
**Credentials to create:** linearApi, linearOAuth2Api, openAiApi, slackApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Linear Trigger"]):::trig
    n1["Only tickets that need to be classified"]:::act
    n2["Update team"]:::act
    n3["Get all linear teams"]:::act
    n4["Set team ID"]:::act
    n5["Set me up"]:::act
    n6{"Check if AI was able to find a team"}:::dec
    n7["Notify in Slack"]:::act
    n8["Merge data"]:::act
    n9>"OpenAI"]:::ai
    n9 --> n8
    n5 --> n1
    n8 --> n6
    n4 --> n2
    n0 --> n5
    n3 --> n8
    n6 -->|yes| n4
    n6 -->|no| n7
    n1 --> n9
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

- E-04 'Linear Trigger' carries a credential id from another instance; reselect it after import
- E-04 'Update team' carries a credential id from another instance; reselect it after import
- E-04 'Get all linear teams' carries a credential id from another instance; reselect it after import
- E-05 'Get all linear teams' has neither retry nor an error path
- E-05 'Get all linear teams' has no timeout
- E-04 'Notify in Slack' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI' carries a credential id from another instance; reselect it after import
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Other_Integrations_and_Use_Cases/Classify%20new%20bugs%20in%20Linear%20with%20OpenAI_s%20GPT-4%20and%20move%20them%20to%20the%20right%20team.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
