# Google analytics template

Send Google analytics to A.I. and save results to baserow This workflow will check for country views, page engagement and google search console results.

**Function:** Marketing / web analytics  
**Tool:** n8n  
**Trigger:** scheduleTrigger  
**Apps:** Baserow, GoogleAnalytics  
**AI:** none  
**Credentials to create:** googleAnalyticsOAuth2, httpHeaderAuth  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Schedule Trigger"]):::trig
    n1(["When clicking ‘Test workflow’"]):::trig
    n2["Get Page Engagement Stats for this week"]:::act
    n3["Get Page Engagement Stats for prior week"]:::act
    n4[["Parse data from Google Analytics"]]:::code
    n5[["Parse GA data"]]:::code
    n6["Get Google Search Results for this week"]:::act
    n7["Get Google Search Results for last week"]:::act
    n8[["Parse Google Analytics Data"]]:::code
    n9[["Parse Google Analytics Data1"]]:::code
    n10["Get Country views data for this week"]:::act
    n11["Get Country views data for last week"]:::act
    n12[["Parse Google analytics data"]]:::code
    n13[["Parse Google analytics data1"]]:::code
    n14["Send page data to A.I."]:::act
    n15["Send page Search data to A.I."]:::act
    n16["Send country view data to A.I."]:::act
    n17["Save A.I. output to Baserow"]:::act
    n5 --> n6
    n0 --> n2
    n14 --> n15
    n8 --> n7
    n12 --> n11
    n9 --> n10
    n13 --> n14
    n15 --> n16
    n16 --> n17
    n4 --> n3
    n1 --> n2
    n11 --> n13
    n10 --> n12
    n7 --> n9
    n6 --> n8
    n2 --> n4
    n3 --> n5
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

- E-04 'Get Page Engagement Stats for this week' carries a credential id from another instance; reselect it after import
- E-04 'Get Google Search Results for this week' carries a credential id from another instance; reselect it after import
- E-04 'Get Google Search Results for last week' carries a credential id from another instance; reselect it after import
- E-04 'Get Country views data for this week' carries a credential id from another instance; reselect it after import
- E-05 'Send page data to A.I.' has neither retry nor an error path
- E-05 'Send page data to A.I.' has no timeout
- E-05 'Send page Search data to A.I.' has neither retry nor an error path
- E-05 'Send page Search data to A.I.' has no timeout

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/AI_Research_RAG_and_Data_Analysis/Send%20Google%20analytics%20data%20to%20A.I.%20to%20analyze%20then%20save%20results%20in%20Baserow.json (also published as 1 near copies)

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
