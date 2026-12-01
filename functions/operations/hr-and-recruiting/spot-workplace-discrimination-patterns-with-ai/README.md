# Spot Workplace Discrimination Patterns with AI

Spot Workplace Discrimination Patterns using ScrapingBee, Glassdoor, OpenAI, and QuickChart Use ScrapingBee to gather raw data from Glassdoor Due to javascript restrictions, a normal HTTP request cannot be used to gather user-reported details from Glassdoor.

**Function:** Operations, HR and finance / hr and recruiting  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** QuickChart  
**AI:** AI nodes, OpenAI  
**Credentials to create:** httpQueryAuth, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When clicking ‘Test workflow’"]):::trig
    n1>"OpenAI Chat Model1"]:::ai
    n2>"OpenAI Chat Model2"]:::ai
    n3["Merge"]:::act
    n4>"OpenAI Chat Model"]:::ai
    n5["SET company_name"]:::act
    n6["Define dictionary of demographic keys"]:::act
    n7["ScrapingBee Search Glassdoor"]:::act
    n8["Extract company url path"]:::act
    n9["ScrapingBee GET company page contents"]:::act
    n10["Extract reviews page url path"]:::act
    n11["ScrapingBee GET Glassdoor Reviews Content"]:::act
    n12["Extract Overall Review Summary"]:::act
    n13["Extract Demographics Module"]:::act
    n14>"Extract overall ratings and distribution percentages"]:::ai
    n15>"Extract demographic distributions"]:::ai
    n16["Define contributions to variance"]:::act
    n17["Set variance and std_dev"]:::act
    n18[["Calculate P-Scores"]]:::code
    n19["Sort Effect Sizes"]:::act
    n20["Calculate Z-Scores and Effect Sizes"]:::act
    n21[["Format dataset for scatterplot"]]:::code
    n22["Specify additional parameters for scatterplot"]:::act
    n23["Quickchart Scatterplot"]:::act
    n24["QuickChart Bar Chart"]:::act
    n25>"Text Analysis of Bias Data"]:::ai
    n3 --> n20
    n5 --> n6
    n4 -.-> n25
    n19 --> n24
    n19 --> n25
    n18 --> n19
    n1 -.-> n15
    n2 -.-> n14
    n8 --> n9
    n17 --> n3
    n13 --> n15
    n7 --> n8
    n10 --> n11
    n12 --> n14
    n21 --> n22
    n16 --> n17
    n15 --> n3
    n0 --> n5
    n20 --> n18
    n20 --> n21
    n6 --> n7
    n9 --> n10
    n11 --> n13
    n11 --> n12
    n22 --> n23
    n14 --> n16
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

- E-04 'OpenAI Chat Model1' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat Model2' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat Model' carries a credential id from another instance; reselect it after import
- E-04 'ScrapingBee Search Glassdoor' carries a credential id from another instance; reselect it after import
- E-05 'ScrapingBee Search Glassdoor' has neither retry nor an error path
- E-05 'ScrapingBee Search Glassdoor' has no timeout
- E-04 'ScrapingBee GET company page contents' carries a credential id from another instance; reselect it after import
- E-05 'ScrapingBee GET company page contents' has neither retry nor an error path

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/AI_Research_RAG_and_Data_Analysis/Spot%20Workplace%20Discrimination%20Patterns%20with%20AI.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
