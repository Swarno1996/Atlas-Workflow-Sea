# Enrich Pipedrive's Organization Data with OpenAI GPT-4o & Notify it in Slack

Enriches Pipedrive organization data by scraping website content, using OpenAI GPT-4o to generate a summary, and adding it as a note in Pipedrive, then notifying a Slack channel.

**Function:** Sales / prospecting and enrichment  
**Tool:** n8n  
**Trigger:** pipedriveTrigger  
**Apps:** Pipedrive, Slack  
**AI:** AI nodes  
**Credentials to create:** openAiApi, pipedriveApi, slackApi, slackOAuth2Api  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Pipedrive Trigger - An Organization is created"]):::trig
    n1["Pipedrive - Create a Note with OpenAI output"]:::act
    n2[["Code - Markdown to Slack Markdown"]]:::code
    n3["Scrapingbee - Get Organization's URL content"]:::act
    n4["HTML To Markdown"]:::act
    n5["Slack - Notify "]:::act
    n6>"OpenAI - Message GPT-4o with Scraped Data"]:::ai
    n4 --> n2
    n2 --> n5
    n6 --> n1
    n1 --> n4
    n3 --> n6
    n0 --> n3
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

- E-05 'Scrapingbee - Get Organization's URL content' has neither retry nor an error path
- E-05 'Scrapingbee - Get Organization's URL content' has no timeout

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Slack/Enrich%20Pipedrive_s%20Organization%20Data%20with%20OpenAI%20GPT-4o%20%26%20Notify%20it%20in%20Slack.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
