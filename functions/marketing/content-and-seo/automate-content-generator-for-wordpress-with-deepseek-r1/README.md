# Automate Content Generator for WordPress with DeepSeek R1

This workflow automates content generation for WordPress using the DeepSeek R1 AI model, enabling rapid content creation.

**Function:** Marketing / content and seo  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** Google Sheets, Wordpress  
**AI:** AI nodes  
**Credentials to create:** googleSheetsOAuth2Api, openAiApi, wooCommerceApi, wordpressApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When clicking ‘Test workflow’"]):::trig
    n1["Get Ideas"]:::act
    n2["Set your prompt"]:::act
    n3["Create post on Wordpress"]:::act
    n4["Upload image"]:::act
    n5["Set Image"]:::act
    n6["Update Sheet"]:::act
    n7>"Generate article with DeepSeek"]:::ai
    n8>"Generate title with DeepSeek"]:::ai
    n9>"Generate Image with DALL-E"]:::ai
    n1 --> n2
    n5 --> n6
    n4 --> n5
    n2 --> n7
    n3 --> n9
    n9 --> n4
    n8 --> n3
    n7 --> n8
    n0 --> n1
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

- E-04 'Get Ideas' carries a credential id from another instance; reselect it after import
- E-04 'Create post on Wordpress' carries a credential id from another instance; reselect it after import
- E-04 'Upload image' carries a credential id from another instance; reselect it after import
- E-04 'Upload image' carries a credential id from another instance; reselect it after import
- E-05 'Upload image' has neither retry nor an error path
- E-05 'Upload image' has no timeout
- E-04 'Set Image' carries a credential id from another instance; reselect it after import
- E-05 'Set Image' has neither retry nor an error path

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/WordPress/Automate%20Content%20Generator%20for%20WordPress%20with%20DeepSeek%20R1.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
