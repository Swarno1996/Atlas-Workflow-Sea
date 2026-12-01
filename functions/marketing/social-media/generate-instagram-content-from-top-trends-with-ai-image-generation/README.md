# Generate Instagram Content from Top Trends with AI Image Generation

Creates Instagram content by analyzing top trends and generating relevant images using AI.

**Function:** Marketing / social media  
**Tool:** n8n  
**Trigger:** scheduleTrigger  
**Apps:** FacebookGraphApi, Postgres, Telegram  
**AI:** AI nodes  
**Credentials to create:** facebookGraphApi, openAiApi, postgres, telegramApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0{"If media status is finished"}:::dec
    n1{"If media status is finished1"}:::dec
    n2["Telegram"]:::act
    n3["Telegram1"]:::act
    n4["Telegram2"]:::act
    n5["Loop Over Items"]:::act
    n6(["Schedule Trigger1"]):::trig
    n7["Telegram Params"]:::act
    n8["Instagram params"]:::act
    n9["Rapid Api params"]:::act
    n10[["filter the image content"]]:::code
    n11["get top trends on instagram blender3d"]:::act
    n12["get top trends on instagram isometric"]:::act
    n13["merge the array content"]:::act
    n14["Check Data on Database Is Exist"]:::act
    n15{"If Data is Exist"}:::dec
    n16["send error message to telegram"]:::act
    n17["insert data on db"]:::act
    n18>"Analyze Image and give the content"]:::ai
    n19>"Analyze Content And Generate Instagram Caption"]:::ai
    n20["Prepare data on Instagram"]:::act
    n21["Check Status Of Media Before Uploaded"]:::act
    n22["Publish Media on Instagram"]:::act
    n23["Check status of post "]:::act
    n24[["filter the image content-2"]]:::code
    n25["Replicate params"]:::act
    n26["Generate image on flux"]:::act
    n5 --> n14
    n7 --> n9
    n15 -->|yes| n5
    n15 -->|no| n17
    n8 --> n7
    n9 --> n12
    n9 --> n11
    n25 --> n8
    n6 --> n25
    n17 --> n18
    n23 --> n1
    n26 --> n20
    n13 --> n5
    n10 --> n13
    n20 --> n21
    n22 --> n23
    n24 --> n13
    n0 -->|yes| n22
    n0 -->|no| n2
    n1 -->|yes| n3
    n1 -->|no| n4
    n14 --> n15
    n14 --> n16
    n18 --> n19
    n21 --> n0
    n12 --> n10
    n11 --> n24
    n19 --> n26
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

- E-04 'Telegram' carries a credential id from another instance; reselect it after import
- E-04 'Telegram1' carries a credential id from another instance; reselect it after import
- E-04 'Telegram2' carries a credential id from another instance; reselect it after import
- E-05 'get top trends on instagram #blender3d' has neither retry nor an error path
- E-05 'get top trends on instagram #blender3d' has no timeout
- E-05 'get top trends on instagram #isometric' has neither retry nor an error path
- E-05 'get top trends on instagram #isometric' has no timeout
- E-04 'Check Data on Database Is Exist' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Instagram_Twitter_Social_Media/Generate%20Instagram%20Content%20from%20Top%20Trends%20with%20AI%20Image%20Generation.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
