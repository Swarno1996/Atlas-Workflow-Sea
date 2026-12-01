# Learn Anything from HN - Get Top Resource Recommendations from Hacker News

Learn Anything from HN - Get Top Resource Recommendations from Hacker News

**Function:** Research and intelligence / web research  
**Tool:** n8n  
**Trigger:** formTrigger  
**Apps:** EmailSend, HackerNews  
**AI:** AI nodes, Google Gemini  
**Credentials to create:** googlePalmApi, smtp  
**Checked:** lint and import

```mermaid
flowchart LR
    n0>"Google Gemini Chat Model"]:::ai
    n1>"Basic LLM Chain"]:::ai
    n2["SearchAskHN"]:::act
    n3["FindHNComments"]:::act
    n4["CombineIntoSingleText"]:::act
    n5["SplitOutChildrenIDs"]:::act
    n6(["GetTopicFromToLearn"]):::trig
    n7["SendEmailWithTopResources"]:::act
    n8["Convert2HTML"]:::act
    n9["Finished"]:::act
    n2 --> n5
    n8 --> n7
    n3 --> n4
    n1 --> n8
    n6 --> n2
    n5 --> n3
    n4 --> n1
    n0 -.-> n1
    n7 --> n9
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

- E-04 'Google Gemini Chat Model' carries a credential id from another instance; reselect it after import
- E-05 'FindHNComments' has neither retry nor an error path
- E-05 'FindHNComments' has no timeout
- E-04 'SendEmailWithTopResources' carries a credential id from another instance; reselect it after import
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/AI_Research_RAG_and_Data_Analysis/Learn%20Anything%20from%20HN%20-%20Get%20Top%20Resource%20Recommendations%20from%20Hacker%20News.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
