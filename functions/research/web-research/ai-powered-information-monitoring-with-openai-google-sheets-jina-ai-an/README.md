# AI-Powered Information Monitoring with OpenAI, Google Sheets, Jina AI and Slack

Monitors RSS feeds, summarizes articles with OpenAI and Jina AI, classifies them, and sends formatted notifications to Slack, enabling AI-powered information monitoring.

**Function:** Research and intelligence / web research  
**Tool:** n8n  
**Trigger:** scheduleTrigger  
**Apps:** Google Sheets, RssFeedRead, Slack  
**AI:** AI nodes, OpenAI  
**Credentials to create:** googleApi, googleSheetsOAuth2Api, openAiApi, slackApi, slackOAuth2Api  
**Checked:** lint and import

```mermaid
flowchart LR
    n0>"OpenAI Chat Model"]:::ai
    n1>"Basic LLM Chain"]:::ai
    n2(["Schedule Trigger"]):::trig
    n3["RSS Read"]:::act
    n4>"Relevance Classification for Topic Monitoring"]:::ai
    n5["Google Sheets - Get RSS Feed url followed"]:::act
    n6["Slack1"]:::act
    n7["Google Sheets - Get article monitored database"]:::act
    n8[["Code"]]:::code
    n9["No Operation, do nothing"]:::act
    n10{"If"}:::dec
    n11["Jina AI - Read URL"]:::act
    n12["Set field - existing_url"]:::act
    n13>"OpenAI Chat Model1"]:::ai
    n14["Set fields - Not relevant articles"]:::act
    n15["Google Sheets - Add relevant articles"]:::act
    n16["Google Sheets - Add relevant article"]:::act
    n17["Set Fields - Relevant Articles"]:::act
    n10 -->|yes| n4
    n10 -->|no| n9
    n8 --> n10
    n3 --> n8
    n1 --> n6
    n1 --> n17
    n2 --> n7
    n0 -.-> n1
    n11 --> n1
    n13 -.-> n4
    n12 --> n5
    n17 --> n16
    n14 --> n15
    n5 --> n3
    n4 --> n11
    n4 --> n14
    n7 --> n12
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

- E-05 'Jina AI - Read URL' has no timeout

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Slack/AI-Powered%20Information%20Monitoring%20with%20OpenAI%2C%20Google%20Sheets%2C%20Jina%20AI%20and%20Slack.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
