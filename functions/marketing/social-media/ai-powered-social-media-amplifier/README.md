# AI-Powered Social Media Amplifier

Amplifies social media presence using AI.

**Function:** Marketing / social media  
**Tool:** n8n  
**Trigger:** scheduleTrigger  
**Apps:** Airtable, LinkedIn, Telegram, Twitter  
**AI:** AI nodes  
**Credentials to create:** airtableTokenApi, linkedInOAuth2Api, openAiApi, telegramApi, twitterOAuth2Api  
**Checked:** lint and import

```mermaid
flowchart LR
    n0["Crawl HN Home"]:::act
    n1[["Extract Meta"]]:::code
    n2[["Filter Unposted Items"]]:::code
    n3["Visit GH Page"]:::act
    n4["Convert HTML To Markdown"]:::act
    n5["Filter Errored"]:::act
    n6["No Operation, do nothing"]:::act
    n7["Update X Status"]:::act
    n8["LinkedIn"]:::act
    n9["Update L Status"]:::act
    n10["Search Item"]:::act
    n11["Create Item"]:::act
    n12["X"]:::act
    n13[["Validate Generate Content"]]:::code
    n14(["Schedule Trigger"]):::trig
    n15["Merge"]:::act
    n16>"Generate Content"]:::ai
    n17["Ping Me"]:::act
    n18["Wait for 5 mins before posting"]:::act
    n12 --> n7
    n15 --> n2
    n17 --> n18
    n8 --> n9
    n11 --> n17
    n10 --> n15
    n1 --> n10
    n1 --> n15
    n0 --> n1
    n3 --> n4
    n5 --> n11
    n9 --> n6
    n7 --> n6
    n16 --> n13
    n14 --> n0
    n2 --> n3
    n4 --> n16
    n13 --> n5
    n18 --> n12
    n18 --> n8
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

- E-05 'Crawl HN Home' has neither retry nor an error path
- E-05 'Crawl HN Home' has no timeout
- E-05 'Visit GH Page' has neither retry nor an error path
- E-05 'Visit GH Page' has no timeout
- E-04 'Update X Status' carries a credential id from another instance; reselect it after import
- E-04 'LinkedIn' carries a credential id from another instance; reselect it after import
- E-04 'Update L Status' carries a credential id from another instance; reselect it after import
- E-04 'Search Item' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/AI-Powered%20Social%20Media%20Amplifier.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
