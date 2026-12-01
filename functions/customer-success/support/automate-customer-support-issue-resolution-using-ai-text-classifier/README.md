# Automate Customer Support Issue Resolution using AI Text Classifier

Automate Customer Support Issue Resolution using AI Text Classifier. See the sticky notes in the workflow for setup.

**Function:** Customer success and support / support  
**Tool:** n8n  
**Trigger:** scheduleTrigger  
**Apps:** Jira, Notion, Slack  
**AI:** AI nodes, OpenAI  
**Credentials to create:** jiraSoftwareCloudApi, notionApi, openAiApi, slackApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0>"OpenAI Chat Model"]:::ai
    n1>"OpenAI Chat Model1"]:::ai
    n2>"OpenAI Chat Model3"]:::ai
    n3>"OpenAI Chat Model4"]:::ai
    n4(["Schedule Trigger"]):::trig
    n5["Get Issue Comments"]:::act
    n6["Close Issue"]:::act
    n7["Send Reminder"]:::act
    n8["Join Comments"]:::act
    n9["Add Autoclose Message"]:::act
    n10["Ask For Feedback Message"]:::act
    n11["Simplify Thread For AI"]:::act
    n12{"Solution Found?"}:::dec
    n13["Reply to Issue"]:::act
    n14{"Last Message is Not Bot"}:::dec
    n15>"Structured Output Parser"]:::ai
    n16["Get Issue Metadata"]:::act
    n17["Notify Slack Channel"]:::act
    n18["Close Issue2"]:::act
    n19["Get List of Unresolved Long Lived Issues"]:::act
    n20[/"Execute Workflow"/]:::sub
    n21(["Execute Workflow Trigger"]):::trig
    n22>"Customer Satisfaction Agent"]:::ai
    n23>"KnowledgeBase Agent"]:::ai
    n24>"Issue Reminder Agent"]:::ai
    n25["Find Simlar Issues"]:::act
    n26["Query KnowledgeBase"]:::act
    n27["Report Unhappy Resolution"]:::act
    n28>"Classify Current Issue State"]:::ai
    n8 --> n11
    n13 --> n18
    n12 -->|yes| n13
    n12 -->|no| n17
    n4 --> n19
    n0 -.-> n28
    n25 -.-> n23
    n5 --> n8
    n16 --> n5
    n1 -.-> n23
    n2 -.-> n24
    n3 -.-> n22
    n23 --> n12
    n26 -.-> n23
    n24 --> n7
    n17 --> n13
    n9 --> n6
    n11 --> n28
    n14 -->|yes| n24
    n10 --> n6
    n21 --> n16
    n15 -.-> n23
    n22 --> n10
    n22 --> n9
    n22 --> n27
    n28 --> n22
    n28 --> n14
    n28 --> n23
    n19 --> n20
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

- E-04 'OpenAI Chat Model' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat Model1' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat Model3' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat Model4' carries a credential id from another instance; reselect it after import
- E-04 'Get Issue Comments' carries a credential id from another instance; reselect it after import
- E-04 'Close Issue' carries a credential id from another instance; reselect it after import
- E-04 'Send Reminder' carries a credential id from another instance; reselect it after import
- E-04 'Add Autoclose Message' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/Automate%20Customer%20Support%20Issue%20Resolution%20using%20AI%20Text%20Classifier.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
