# Author and Publish Blog Posts From Google Sheets

Enables authoring blog posts in Google Sheets and automatically publishing them to a content management system, simplifying content creation and publishing.

**Function:** Marketing / content and seo  
**Tool:** n8n  
**Trigger:** scheduleTrigger  
**Apps:** Google Sheets  
**AI:** AI nodes, OpenAI  
**Credentials to create:** googleSheetsOAuth2Api, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0["Settings"]:::act
    n1(["ScheduleTrigger"]):::trig
    n2(["ManualTrigger"]):::trig
    n3["Schedule"]:::act
    n4[["Config"]]:::code
    n5["fetchConfig"]:::act
    n6>"AgentLLM"]:::ai
    n7{"IfScheduledNow"}:::dec
    n8[["PreparedData"]]:::code
    n9[["RecombinedDataRow"]]:::code
    n10["SaveBackToSheet"]:::act
    n11{"IfActionPublish"}:::dec
    n12{"IfTakeAction"}:::dec
    n13{"IfPromptExists"}:::dec
    n14>"Basic LLM Chain"]:::ai
    n15["CreatePost"]:::act
    n16["SetToPublish"]:::act
    n17[["PrepareXmlPost"]]:::code
    n18[["HandleXMLRPCResponse"]]:::code
    n19{"PostingSuccessful"}:::dec
    n20["LogStatus"]:::act
    n21["LogPublished"]:::act
    n6 -.-> n14
    n3 --> n8
    n0 --> n5
    n0 --> n3
    n20 --> n10
    n15 --> n18
    n5 --> n4
    n12 -->|yes| n11
    n21 --> n19
    n8 --> n12
    n2 --> n0
    n13 -->|yes| n14
    n7 -->|yes| n17
    n17 --> n15
    n14 --> n9
    n11 -->|yes| n7
    n11 -->|no| n13
    n1 --> n0
    n19 -->|yes| n16
    n9 --> n20
    n18 --> n21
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

- E-04 'Schedule' carries a credential id from another instance; reselect it after import
- E-04 'fetchConfig' carries a credential id from another instance; reselect it after import
- E-04 'AgentLLM' carries a credential id from another instance; reselect it after import
- E-04 'SaveBackToSheet' carries a credential id from another instance; reselect it after import
- E-05 'CreatePost' has neither retry nor an error path
- E-05 'CreatePost' has no timeout
- E-04 'SetToPublish' carries a credential id from another instance; reselect it after import
- E-04 'LogStatus' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Google_Drive_and_Google_Sheets/Author%20and%20Publish%20Blog%20Posts%20From%20Google%20Sheets.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
