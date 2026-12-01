# AI Agent to chat with you Search Console Data, using OpenAI and Postgres

AI Agent to chat with you Search Console Data, using OpenAI and Postgres. See the sticky notes in the workflow for setup.

**Function:** Marketing / web analytics  
**Tool:** n8n  
**Trigger:** webhook  
**Apps:** core nodes only  
**AI:** AI nodes, OpenAI  
**Credentials to create:** httpBasicAuth, oAuth2Api, openAiApi, postgres  
**Checked:** lint and import

```mermaid
flowchart LR
    n0>"Postgres Chat Memory"]:::ai
    n1>"OpenAI Chat Model"]:::ai
    n2["Set fields"]:::act
    n3(["Webhook - ChatInput"]):::trig
    n4["Respond to Webhook"]:::act
    n5>"Call Search Console Tool"]:::ai
    n6(["Tool calling"]):::trig
    n7{"Switch"}:::dec
    n8["Set fields - Consruct API CALL"]:::act
    n9["Set fields - Create searchConsoleDataArray"]:::act
    n10["Set fields - Create searchConsoleDataArray 2"]:::act
    n11["Search Console - Get Custom Insights"]:::act
    n12[" Search Console - Get List of Properties"]:::act
    n13["Array aggregation - response to AI Agent"]:::act
    n14["Array aggregation - response to AI Agent1"]:::act
    n15>"AI Agent"]:::ai
    n7 -->|custom_insights| n11
    n7 -->|website_list| n12
    n15 --> n4
    n2 --> n15
    n6 --> n8
    n1 -.-> n15
    n3 --> n2
    n0 -.-> n15
    n5 -.-> n15
    n8 --> n7
    n11 --> n9
    n12 --> n10
    n9 --> n13
    n10 --> n14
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

- E-05 'Search Console - Get Custom Insights' has neither retry nor an error path
- E-05 'Search Console - Get Custom Insights' has no timeout
- E-05 '## Search Console - Get List of Properties' has neither retry nor an error path
- E-05 '## Search Console - Get List of Properties' has no timeout

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/AI%20Agent%20to%20chat%20with%20you%20Search%20Console%20Data%2C%20using%20OpenAI%20and%20Postgres.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
