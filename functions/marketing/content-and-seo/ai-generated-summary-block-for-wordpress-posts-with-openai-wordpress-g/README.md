# AI-Generated Summary Block for WordPress Posts - with OpenAI, WordPress, Google Sheets & Slack

AI-Generated Summary Block for WordPress Posts - with OpenAI, WordPress, Google Sheets & Slack. See the sticky notes in the workflow for setup.

**Function:** Marketing / content and seo  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** Google Sheets, Slack, Wordpress  
**AI:** AI nodes, OpenAI  
**Credentials to create:** googleApi, googleSheetsOAuth2Api, httpHeaderAuth, openAiApi, slackApi, slackOAuth2Api, wordpressApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When clicking ‘Test workflow’"]):::trig
    n1>"Text Classifier"]:::ai
    n2>"OpenAI Chat Model"]:::ai
    n3["Loop Over Items"]:::act
    n4{"If"}:::dec
    n5(["Webhook"]):::trig
    n6(["Schedule Trigger"]):::trig
    n7["Wordpress - Update Post"]:::act
    n8["Google Sheets - Get rows"]:::act
    n9["HTML to Markdown"]:::act
    n10>"OpenAI"]:::ai
    n11["Google Sheets - Add Row"]:::act
    n12["Slack - Notify Channel"]:::act
    n13["Set fields - From Webhook input"]:::act
    n14["Date & Time - Substract"]:::act
    n15["Set fields - Prepare data for Gsheets & Slack"]:::act
    n16["WordPress - Get Post2"]:::act
    n17["No Operation, do nothing"]:::act
    n18["WordPress - Get Last Posts"]:::act
    n19["WordPress - Get Post1"]:::act
    n20["WordPress - Get All Posts"]:::act
    n4 -->|yes| n3
    n4 -->|no| n16
    n10 --> n7
    n5 --> n13
    n3 --> n17
    n3 --> n8
    n1 --> n10
    n1 --> n3
    n9 --> n1
    n6 --> n14
    n2 -.-> n1
    n16 --> n9
    n12 --> n3
    n14 --> n18
    n11 --> n12
    n7 --> n15
    n8 --> n4
    n20 --> n3
    n13 --> n19
    n0 --> n20
    n15 --> n11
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

- E-05 'Wordpress - Update Post' has neither retry nor an error path
- E-05 'Wordpress - Update Post' has no timeout

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/AI-Generated%20Summary%20Block%20for%20WordPress%20Posts.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
