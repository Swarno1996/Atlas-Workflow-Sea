# News Extraction

Select only the newest news: todays date going back xy days Extracting the individual links of the press release page in order to retrieve the individual posts on their respective url Extracting the dates of the posts of the press release page.

**Function:** Research and intelligence / web research  
**Tool:** n8n  
**Trigger:** scheduleTrigger  
**Apps:** NocoDb, OpenAI  
**AI:** none  
**Credentials to create:** nocoDbApiToken, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0["Extract the HTML with the right css class"]:::act
    n1["Summary"]:::act
    n2["Keywords"]:::act
    n3["Rename keywords"]:::act
    n4["Rename Summary"]:::act
    n5["Merge"]:::act
    n6["Extract date"]:::act
    n7[["Select posts of last 7 days"]]:::code
    n8["Merge date & links"]:::act
    n9["HTTP Request1"]:::act
    n10["Merge Content with Date & Link"]:::act
    n11["Extract individual posts"]:::act
    n12["Merge ChatGPT output with Date & Link"]:::act
    n13["Retrieve the web page for further processsing"]:::act
    n14(["Schedule Trigger each week"]):::trig
    n15["NocoDB news database"]:::act
    n16["Create single link items"]:::act
    n17["Create single date items"]:::act
    n5 --> n12
    n1 --> n4
    n2 --> n3
    n6 --> n17
    n9 --> n11
    n4 --> n5
    n3 --> n5
    n8 --> n7
    n17 --> n8
    n16 --> n8
    n11 --> n10
    n14 --> n13
    n7 --> n10
    n7 --> n9
    n10 --> n1
    n10 --> n2
    n10 --> n12
    n12 --> n15
    n0 --> n16
    n13 --> n0
    n13 --> n6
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

- E-04 'Summary' carries a credential id from another instance; reselect it after import
- E-04 'Keywords' carries a credential id from another instance; reselect it after import
- E-05 'HTTP Request1' has neither retry nor an error path
- E-05 'HTTP Request1' has no timeout
- E-05 'Retrieve the web page for further processsing' has neither retry nor an error path
- E-05 'Retrieve the web page for further processsing' has no timeout
- E-04 'NocoDB news database' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/AI_Research_RAG_and_Data_Analysis/Scrape%20and%20summarize%20posts%20of%20a%20news%20site%20without%20RSS%20feed%20using%20AI%20and%20save%20them%20to%20a%20NocoDB.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
