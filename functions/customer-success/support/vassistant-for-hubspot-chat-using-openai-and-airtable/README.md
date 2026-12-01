# vAssistant for Hubspot Chat using OpenAi and Airtable

This workflow integrates an OpenAI assistant with HubSpot Chat and Airtable to provide automated responses and manage customer interactions. It fetches chat messages, processes them with AI, and can store relevant information in Airtable.

**Function:** Customer success and support / support  
**Tool:** n8n  
**Trigger:** webhook  
**Apps:** Airtable  
**AI:** AI nodes  
**Credentials to create:** airtableTokenApi, hubspotAppToken, hubspotDeveloperApi, hubspotOAuth2Api, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0["getHubspotMessage"]:::act
    n1["OpenAi Create Thread"]:::act
    n2["OpenAI Run"]:::act
    n3["Get Run"]:::act
    n4["Get Last Message"]:::act
    n5["HTTP Request"]:::act
    n6{"Completed, Action or Inprogress"}:::dec
    n7["Wait"]:::act
    n8["Wait1"]:::act
    n9["Submit Data"]:::act
    n10{"Select Function"}:::dec
    n11[["Code1"]]:::code
    n12["Wait2"]:::act
    n13["HTTP Request1"]:::act
    n14[["Code"]]:::code
    n15["Submit Data1"]:::act
    n16["Wait3"]:::act
    n17["respondHubspotMessage1"]:::act
    n18{"IF"}:::dec
    n19["Airtable"]:::act
    n20{"IF1"}:::dec
    n21["createThread"]:::act
    n22["OpenAI Run1"]:::act
    n23{"IF2"}:::dec
    n24>"OpenAI"]:::ai
    n25(["Webhook"]):::trig
    n18 -->|yes| n19
    n20 -->|yes| n1
    n20 -->|no| n24
    n23 -->|yes| n0
    n14 --> n15
    n7 --> n3
    n11 --> n9
    n8 --> n3
    n12 --> n3
    n16 --> n3
    n24 --> n22
    n3 --> n6
    n25 --> n23
    n19 --> n20
    n2 --> n3
    n22 --> n3
    n9 --> n12
    n5 --> n11
    n15 --> n16
    n21 --> n2
    n13 --> n14
    n10 -->|other| n5
    n10 -->|other| n13
    n4 --> n17
    n0 --> n18
    n1 --> n21
    n6 -->|other| n4
    n6 -->|other| n10
    n6 -->|other| n8
    n6 -->|other| n7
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

- E-04 'getHubspotMessage' carries a credential id from another instance; reselect it after import
- E-04 'getHubspotMessage' carries a credential id from another instance; reselect it after import
- E-04 'getHubspotMessage' carries a credential id from another instance; reselect it after import
- E-05 'getHubspotMessage' has neither retry nor an error path
- E-05 'getHubspotMessage' has no timeout
- E-04 'OpenAi Create Thread' carries a credential id from another instance; reselect it after import
- E-05 'OpenAi Create Thread' has neither retry nor an error path
- E-05 'OpenAi Create Thread' has no timeout

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Airtable/vAssistant%20for%20Hubspot%20Chat%20using%20OpenAi%20and%20Airtable.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
