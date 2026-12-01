# Umami analytics template

Send data from Umami to A.I. and then save to Baserow You can find out more about the stats available in the Umami API Read the case study here.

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
    n2["Get view stats from Umami"]:::act
    n3[["Parse Umami data"]]:::code
    n4["Send data to A.I."]:::act
    n5["Get page data from Umami"]:::act
    n6[["Parse Umami data1"]]:::code
    n7["Get page view data from Umami"]:::act
    n8[["Parse Umami"]]:::code
    n9["Send data to A.I.1"]:::act
    n10["Save data to Baserow"]:::act
    n8 --> n9
    n3 --> n4
    n1 --> n2
    n6 --> n7
    n4 --> n5
    n9 --> n10
    n5 --> n6
    n2 --> n3
    n7 --> n8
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

- E-04 'Get view stats from Umami' carries a credential id from another instance; reselect it after import
- E-05 'Get view stats from Umami' has neither retry nor an error path
- E-05 'Get view stats from Umami' has no timeout
- E-04 'Send data to A.I.' carries a credential id from another instance; reselect it after import
- E-05 'Send data to A.I.' has neither retry nor an error path
- E-05 'Send data to A.I.' has no timeout
- E-04 'Get page data from Umami' carries a credential id from another instance; reselect it after import
- E-05 'Get page data from Umami' has neither retry nor an error path

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/AI_Research_RAG_and_Data_Analysis/Summarize%20Umami%20data%20with%20AI%20%28via%20Openrouter%29%20and%20save%20it%20to%20Baserow.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
