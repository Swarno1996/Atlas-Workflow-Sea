# Visual Regression Testing with Apify and AI Vision Model

Part A. Generate Base Images Before we can run our visual regression tests, we must generate a series of base screenshots to compare against.

**Function:** Engineering, IT and security / devops and monitoring  
**Tool:** n8n  
**Trigger:** scheduleTrigger  
**Apps:** Google Drive, Google Sheets, Linear  
**AI:** AI nodes, Google Gemini  
**Credentials to create:** googleDriveOAuth2Api, googlePalmApi, googleSheetsOAuth2Api, httpQueryAuth, linearApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0["Base Image"]:::act
    n1>"Google Gemini Chat Model"]:::ai
    n2>"Structured Output Parser"]:::ai
    n3["Loop Over Items"]:::act
    n4["Wait"]:::act
    n5["Download Screenshot"]:::act
    n6["Upload to Drive"]:::act
    n7["Update Base Image"]:::act
    n8["Merge"]:::act
    n9(["Schedule Trigger"]):::trig
    n10["Get URLs with Missing Base Images"]:::act
    n11["Run Webpage Screenshot"]:::act
    n12["Run Webpage Screenshot1"]:::act
    n13["Has Changes"]:::act
    n14["Combine Row and Result"]:::act
    n15["Wait1"]:::act
    n16["Aggregate"]:::act
    n17["Create Report"]:::act
    n18(["When clicking ‘Test workflow’"]):::trig
    n19["Get Webpages List"]:::act
    n20["For Each Webpage..."]:::act
    n21["Download New Screenshot"]:::act
    n22["Combine Screenshots"]:::act
    n23>"Visual Regression Agent"]:::ai
    n4 --> n3
    n8 --> n5
    n15 --> n20
    n16 --> n17
    n0 --> n22
    n13 --> n16
    n3 --> n8
    n3 --> n11
    n6 --> n7
    n9 --> n19
    n19 --> n20
    n22 --> n23
    n5 --> n6
    n20 --> n14
    n20 --> n0
    n20 --> n12
    n14 --> n13
    n11 --> n4
    n21 --> n22
    n12 --> n21
    n23 --> n15
    n1 -.-> n23
    n2 -.-> n23
    n10 --> n3
    n10 --> n8
    n18 --> n10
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

- E-04 'Base Image' carries a credential id from another instance; reselect it after import
- E-04 'Google Gemini Chat Model' carries a credential id from another instance; reselect it after import
- E-05 'Download Screenshot' has neither retry nor an error path
- E-05 'Download Screenshot' has no timeout
- E-04 'Upload to Drive' carries a credential id from another instance; reselect it after import
- E-04 'Update Base Image' carries a credential id from another instance; reselect it after import
- E-04 'Get URLs with Missing Base Images' carries a credential id from another instance; reselect it after import
- E-04 'Run Webpage Screenshot' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/AI_Research_RAG_and_Data_Analysis/Visual%20Regression%20Testing%20with%20Apify%20and%20AI%20Vision%20Model.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
