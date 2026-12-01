# Auto-Tag Blog Posts in WordPress with AI

This workflow automatically tags WordPress blog posts using AI, improving SEO and content discoverability.

**Function:** Marketing / content and seo  
**Tool:** n8n  
**Trigger:** rssFeedReadTrigger  
**Apps:** RssFeedRead, Wordpress  
**AI:** AI nodes, OpenAI  
**Credentials to create:** openAiApi, wordpressApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0>"OpenAI Chat Model"]:::ai
    n1>"Auto-fixing Output Parser"]:::ai
    n2>"OpenAI Chat Model1"]:::ai
    n3>"Structured Output Parser"]:::ai
    n4(["RSS Feed Trigger"]):::trig
    n5["Return article details"]:::act
    n6["Split Out"]:::act
    n7["Loop over articles"]:::act
    n8["SET initial record"]:::act
    n9["GET WP tags"]:::act
    n10["POST WP tags"]:::act
    n11["GET updated WP tags"]:::act
    n12["Keep matches"]:::act
    n13["Combine tag_ids"]:::act
    n14["Combine slugs"]:::act
    n15{"If"}:::dec
    n16["MOCK article"]:::act
    n17[["Return missing tags"]]:::code
    n18["Wordpress"]:::act
    n19(["Demo Usage in Another Workflow"]):::trig
    n20[/"Auto-Tag Posts in WordPress"/]:::sub
    n21>"Generate tags for article"]:::ai
    n15 -->|yes| n11
    n15 -->|no| n6
    n6 --> n10
    n9 --> n14
    n12 --> n13
    n16 --> n20
    n10 --> n11
    n14 --> n17
    n13 --> n7
    n4 --> n21
    n0 -.-> n21
    n7 --> n8
    n2 -.-> n1
    n8 --> n9
    n11 --> n12
    n17 --> n15
    n5 --> n18
    n3 -.-> n1
    n1 -.-> n21
    n21 --> n16
    n20 --> n5
    n19 --> n7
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
- E-04 'OpenAI Chat Model1' carries a credential id from another instance; reselect it after import
- E-04 'GET WP tags' carries a credential id from another instance; reselect it after import
- E-05 'GET WP tags' has neither retry nor an error path
- E-05 'GET WP tags' has no timeout
- E-04 'POST WP tags' carries a credential id from another instance; reselect it after import
- E-05 'POST WP tags' has neither retry nor an error path
- E-05 'POST WP tags' has no timeout

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/WordPress/Auto-Tag%20Blog%20Posts%20in%20WordPress%20with%20AI.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
