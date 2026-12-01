# Sentiment Analysis Tracking on Support Issues with Linear and Slack

Tracks sentiment on support issues by integrating with Linear and Slack, performing sentiment analysis using OpenAI on Linear comments, and notifying relevant Slack channels.

**Function:** Customer success and support / support  
**Tool:** n8n  
**Trigger:** airtableTrigger  
**Apps:** Airtable, Graphql, Slack  
**AI:** AI nodes, OpenAI  
**Credentials to create:** airtableTokenApi, httpHeaderAuth, openAiApi, slackApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0["Issues to List"]:::act
    n1>"OpenAI Chat Model"]:::ai
    n2["Combine Sentiment Analysis"]:::act
    n3>"Sentiment over Issue Comments"]:::ai
    n4["Copy of Issue"]:::act
    n5["For Each Issue..."]:::act
    n6["Get Existing Sentiment"]:::act
    n7["Update Row"]:::act
    n8(["Airtable Trigger"]):::trig
    n9{"Sentiment Transition"}:::dec
    n10["Fetch Active Linear Issues"]:::act
    n11(["Schedule Trigger"]):::trig
    n12["Deduplicate Notifications"]:::act
    n13["Report Issue Negative Transition"]:::act
    n7 --> n5
    n4 --> n6
    n0 --> n3
    n8 --> n9
    n11 --> n10
    n5 --> n4
    n1 -.-> n3
    n9 -->|NON-NEGATIVE to NEGATIVE| n12
    n6 --> n7
    n12 --> n13
    n2 --> n5
    n10 --> n0
    n3 --> n2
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
- E-04 'Get Existing Sentiment' carries a credential id from another instance; reselect it after import
- E-04 'Update Row' carries a credential id from another instance; reselect it after import
- E-04 'Airtable Trigger' carries a credential id from another instance; reselect it after import
- E-04 'Fetch Active Linear Issues' carries a credential id from another instance; reselect it after import
- E-04 'Report Issue Negative Transition' carries a credential id from another instance; reselect it after import
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Slack/Sentiment%20Analysis%20Tracking%20on%20Support%20Issues%20with%20Linear%20and%20Slack.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
