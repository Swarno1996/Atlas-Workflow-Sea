# SERPBear analytics template

Send Matomo analytics to A.I. and save results to baserow This workflow will check the Google keywords for your site and it's rank.

**Function:** Marketing / web analytics  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** Baserow  
**AI:** none  
**Credentials to create:** baserowApi, httpHeaderAuth  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When clicking ‘Test workflow’"]):::trig
    n1(["Schedule Trigger"]):::trig
    n2["Get data from SerpBear"]:::act
    n3[["Parse data from SerpBear"]]:::code
    n4["Send data to A.I. for analysis"]:::act
    n5["Save data to Baserow"]:::act
    n1 --> n2
    n2 --> n3
    n3 --> n4
    n4 --> n5
    n0 --> n2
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

- E-04 'Get data from SerpBear' carries a credential id from another instance; reselect it after import
- E-05 'Get data from SerpBear' has neither retry nor an error path
- E-05 'Get data from SerpBear' has no timeout
- E-04 'Send data to A.I. for analysis' carries a credential id from another instance; reselect it after import
- E-05 'Send data to A.I. for analysis' has neither retry nor an error path
- E-05 'Send data to A.I. for analysis' has no timeout
- E-04 'Save data to Baserow' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/AI_Research_RAG_and_Data_Analysis/Summarize%20SERPBear%20data%20with%20AI%20%28via%20Openrouter%29%20and%20save%20it%20to%20Baserow.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
