# Classify lemlist replies using OpenAI and automate reply handling

Classify lemlist replies using OpenAI and automate reply handling. See the sticky notes in the workflow for setup.

**Function:** Sales / outreach and replies  
**Tool:** n8n  
**Trigger:** lemlistTrigger  
**Apps:** Lemlist, Slack  
**AI:** AI nodes, OpenAI  
**Credentials to create:** lemlistApi, openAiApi, slackApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0["Format text with Markdown"]:::act
    n1(["Lemlist Trigger - On new reply"]):::trig
    n2>"OpenAI Chat Model"]:::ai
    n3>"Structured Output Parser"]:::ai
    n4["Send alert to Slack"]:::act
    n5["Lemlist - Unsubscribe"]:::act
    n6["lemlist - Mark as interested"]:::act
    n7>"Categorize lemlist reply"]:::ai
    n8["Merge data"]:::act
    n9{"Route reply to the right branch"}:::dec
    n8 --> n9
    n2 -.-> n7
    n7 --> n8
    n3 -.-> n7
    n0 --> n8
    n0 --> n7
    n1 --> n0
    n9 -->|Send all replies to Slack| n4
    n9 -->|Unsubscribe| n5
    n9 -->|Interested| n6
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

- E-05 'lemlist - Mark as interested' has neither retry nor an error path
- E-05 'lemlist - Mark as interested' has no timeout
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Gmail_and_Email_Automation/Classify%20lemlist%20replies%20using%20OpenAI%20and%20automate%20reply%20handling.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
