# Customer Support Channel and Ticketing System with Slack and Linear

Automates customer support by querying Slack for messages with a ticket emoji, deciding if a new Linear ticket is needed, creating or updating tickets, and notifying Slack.

**Function:** Customer success and support / support  
**Tool:** n8n  
**Trigger:** scheduleTrigger  
**Apps:** Linear, Slack  
**AI:** AI nodes, OpenAI  
**Credentials to create:** linearApi, openAiApi, slackApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0["Slack"]:::act
    n1>"OpenAI Chat Model"]:::ai
    n2>"Structured Output Parser"]:::ai
    n3(["Schedule Trigger"]):::trig
    n4["Get Values"]:::act
    n5{"Create New Ticket?"}:::dec
    n6["Get Existing Issues"]:::act
    n7>"Generate Ticket Using ChatGPT"]:::ai
    n8["Create Ticket"]:::act
    n9["Merge"]:::act
    n10["Get Hashes Only"]:::act
    n11["Collect Descriptions"]:::act
    n9 --> n5
    n0 --> n4
    n4 --> n9
    n4 --> n6
    n10 --> n9
    n3 --> n0
    n1 -.-> n7
    n5 -->|yes| n7
    n6 --> n11
    n11 --> n10
    n2 -.-> n7
    n7 --> n8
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

- E-04 'Slack' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat Model' carries a credential id from another instance; reselect it after import
- E-04 'Get Existing Issues' carries a credential id from another instance; reselect it after import
- E-04 'Create Ticket' carries a credential id from another instance; reselect it after import
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Slack/Customer%20Support%20Channel%20and%20Ticketing%20System%20with%20Slack%20and%20Linear.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
