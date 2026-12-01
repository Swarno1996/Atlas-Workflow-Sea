# Automate Blog Creation in Brand Voice with AI

This workflow automates the creation of blog posts, ensuring they adhere to a specific brand voice using AI.

**Function:** Marketing / content and seo  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** Wordpress  
**AI:** AI nodes, OpenAI  
**Credentials to create:** openAiApi, wordpressApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When clicking ‘Test workflow’"]):::trig
    n1>"OpenAI Chat Model"]:::ai
    n2>"OpenAI Chat Model1"]:::ai
    n3>"OpenAI Chat Model2"]:::ai
    n4>"Extract Voice Characteristics"]:::ai
    n5["Get Blog"]:::act
    n6["Get Article"]:::act
    n7["Extract Article URLs"]:::act
    n8["Split Out URLs"]:::act
    n9["Latest Articles"]:::act
    n10["Extract Article Content"]:::act
    n11["Combine Articles"]:::act
    n12["Article Style & Brand Voice"]:::act
    n13["Save as Draft"]:::act
    n14>"Capture Existing Article Structure"]:::ai
    n15["Markdown"]:::act
    n16>"Content Generation Agent"]:::ai
    n17["New Article Instruction"]:::act
    n5 --> n7
    n15 --> n11
    n6 --> n10
    n8 --> n9
    n9 --> n6
    n11 --> n14
    n11 --> n4
    n1 -.-> n4
    n2 -.-> n16
    n3 -.-> n14
    n7 --> n8
    n10 --> n15
    n17 --> n16
    n16 --> n13
    n12 --> n17
    n4 --> n12
    n0 --> n5
    n14 --> n12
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
- E-04 'OpenAI Chat Model2' carries a credential id from another instance; reselect it after import
- E-05 'Get Blog' has neither retry nor an error path
- E-05 'Get Blog' has no timeout
- E-05 'Get Article' has neither retry nor an error path
- E-05 'Get Article' has no timeout
- E-04 'Save as Draft' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/WordPress/Automate%20Blog%20Creation%20in%20Brand%20Voice%20with%20AI.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
