# Watch competitor hiring across four ATS job boards

Reads the Greenhouse, Lever, Ashby and SmartRecruiters boards of the companies you list every morning and reports only the adverts that are new since the previous run. Uses the verified Apify node, so it works on n8n Cloud.

**Function:** Research and intelligence / competitor and market  
**Tool:** n8n  
**Trigger:** scheduleTrigger  
**Apps:** Apify, Slack  
**AI:** none  
**Credentials to create:** slackApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Every morning at eight"]):::trig
    n1["Companies to watch"]:::act
    n2["Read every board"]:::act
    n3["Only the ones I have not seen"]:::act
    n4["Keep what is worth reading"]:::act
    n5["Tell the channel"]:::act
    n0 --> n1
    n1 --> n2
    n2 --> n3
    n3 --> n4
    n4 --> n5
    classDef trig fill:#efe5cf,stroke:#2a2018,color:#2a2018
    classDef dec fill:#fff8e8,stroke:#9a2a1c,color:#2a2018
    classDef code fill:#e6efe9,stroke:#2f5d50,color:#1d332c
    classDef store fill:#e9e4f2,stroke:#4b3d78,color:#2a2240
    classDef sub fill:#e3edf5,stroke:#2b4f6e,color:#1c3247
    classDef ai fill:#f6e7e1,stroke:#9a2a1c,color:#3d1a12
    classDef act fill:#ffffff,stroke:#6b5f50,color:#2a2018
```

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Other_Integrations_and_Use_Cases/Watch%20competitor%20hiring%20across%20four%20ATS%20job%20boards.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
