# Optimize & Update Printify Title and Description

Automates optimization of Printify product titles and descriptions.

**Function:** Sales / ecommerce  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** Google Sheets  
**AI:** AI nodes  
**Credentials to create:** googleSheetsOAuth2Api, googleSheetsTriggerOAuth2Api, httpHeaderAuth, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When clicking ‘Test workflow’"]):::trig
    n1["Printify - Get Shops"]:::act
    n2["Printify - Get Products"]:::act
    n3["Split Out"]:::act
    n4["Loop Over Items"]:::act
    n5["Split - id, title, desc"]:::act
    n6>"Calculator"]:::ai
    n7>"Wikipedia"]:::ai
    n8["Printify - Update Product"]:::act
    n9["Brand Guidelines + Custom Instructions"]:::act
    n10(["Google Sheets Trigger"]):::trig
    n11["Printify - Get Shops1"]:::act
    n12["GS - Add Product Option"]:::act
    n13["Update Product Option"]:::act
    n14{"If1"}:::dec
    n15["Number of Options"]:::act
    n16[["Calculate Options"]]:::code
    n17["Remember Options"]:::act
    n18>"Generate Title and Desc"]:::ai
    n19{"If"}:::dec
    n19 -->|yes| n11
    n14 -->|yes| n4
    n14 -->|no| n12
    n3 --> n4
    n7 -.-> n18
    n6 -.-> n18
    n4 --> n5
    n17 --> n16
    n16 --> n14
    n15 --> n16
    n1 --> n2
    n10 --> n19
    n11 --> n8
    n13 --> n17
    n12 --> n18
    n18 --> n13
    n2 --> n3
    n5 --> n15
    n0 --> n9
    n9 --> n1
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

- E-04 'Printify - Get Shops' carries a credential id from another instance; reselect it after import
- E-05 'Printify - Get Shops' has neither retry nor an error path
- E-05 'Printify - Get Shops' has no timeout
- E-04 'Printify - Get Products' carries a credential id from another instance; reselect it after import
- E-05 'Printify - Get Products' has neither retry nor an error path
- E-05 'Printify - Get Products' has no timeout
- E-04 'Printify - Update Product' carries a credential id from another instance; reselect it after import
- E-05 'Printify - Update Product' has neither retry nor an error path

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Other_Integrations_and_Use_Cases/Optimize%20%26%20Update%20Printify%20Title%20and%20Description%20Workflow.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
