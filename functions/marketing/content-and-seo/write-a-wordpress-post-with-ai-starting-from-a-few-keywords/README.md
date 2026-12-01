# Write a WordPress post with AI (starting from a few keywords)

This workflow uses AI to write WordPress posts based on a few keywords, simplifying the content creation process.

**Function:** Marketing / content and seo  
**Tool:** n8n  
**Trigger:** formTrigger  
**Apps:** Wordpress  
**AI:** AI nodes  
**Credentials to create:** openAiApi, wordpressApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Form"]):::trig
    n1["Settings"]:::act
    n2{"Check data consistency"}:::dec
    n3["Split out chapters"]:::act
    n4["Merge chapters title and text"]:::act
    n5[["Final article text"]]:::code
    n6["Post on Wordpress"]:::act
    n7["Upload media"]:::act
    n8["Set image ID for the post"]:::act
    n9["Respond: Success"]:::act
    n10["Respond: Error"]:::act
    n11>"Generate featured image"]:::ai
    n12>"Wikipedia"]:::ai
    n13>"Create post title and structure"]:::ai
    n14>"Create chapters text"]:::ai
    n0 --> n1
    n1 --> n13
    n12 -.-> n13
    n7 --> n8
    n6 --> n11
    n5 --> n6
    n3 --> n4
    n3 --> n14
    n14 --> n4
    n2 -->|yes| n3
    n2 -->|no| n10
    n11 --> n7
    n8 --> n9
    n4 --> n5
    n13 --> n2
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

- E-04 'Post on Wordpress' carries a credential id from another instance; reselect it after import
- E-04 'Upload media' carries a credential id from another instance; reselect it after import
- E-05 'Upload media' has neither retry nor an error path
- E-05 'Upload media' has no timeout
- E-04 'Set image ID for the post' carries a credential id from another instance; reselect it after import
- E-05 'Set image ID for the post' has neither retry nor an error path
- E-05 'Set image ID for the post' has no timeout
- E-04 'Generate featured image' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/WordPress/Write%20a%20WordPress%20post%20with%20AI%20%28starting%20from%20a%20few%20keywords%29.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
