# Auto Categorise Outlook Emails with AI

Automatically categorizes Outlook emails using AI models. Moves messages to folders and assigns categories based on content, reducing manual sorting.

**Function:** Personal productivity / email and calendar  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** MicrosoftOutlook  
**AI:** AI nodes, LmChatOllama  
**Credentials to create:** none  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When clicking ‘Test workflow’"]):::trig
    n1>"Ollama Chat Model1"]:::ai
    n2["Microsoft Outlook10"]:::act
    n3["Microsoft Outlook12"]:::act
    n4["Loop Over Items1"]:::act
    n5["Microsoft Outlook13"]:::act
    n6["Microsoft Outlook15"]:::act
    n7["Microsoft Outlook16"]:::act
    n8["Microsoft Outlook17"]:::act
    n9["Microsoft Outlook18"]:::act
    n10["Microsoft Outlook19"]:::act
    n11["Markdown1"]:::act
    n12["varEmal1"]:::act
    n13["Microsoft Outlook20"]:::act
    n14["Microsoft Outlook21"]:::act
    n15["Filter1"]:::act
    n16{"If1"}:::dec
    n17["Microsoft Outlook22"]:::act
    n18["Catch Errors1"]:::act
    n19["varJSON1"]:::act
    n20["Microsoft Outlook23"]:::act
    n21["varID & Category1"]:::act
    n22["Microsoft Outlook Move Message1"]:::act
    n23>"AI Agent1"]:::ai
    n24["Merge1"]:::act
    n25{"Switch1"}:::dec
    n16 -->|yes| n22
    n16 -->|no| n24
    n24 --> n4
    n15 --> n4
    n25 -->|junk| n3
    n25 -->|receipt| n5
    n25 -->|SaaS| n9
    n25 -->|community| n7
    n25 -->|action| n13
    n25 -->|business| n17
    n25 -->|other| n14
    n12 --> n21
    n19 --> n25
    n19 --> n18
    n23 --> n19
    n11 --> n12
    n18 --> n4
    n4 --> n11
    n21 --> n23
    n1 -.-> n23
    n2 --> n24
    n3 --> n2
    n5 --> n6
    n6 --> n24
    n7 --> n8
    n8 --> n24
    n9 --> n10
    n10 --> n24
    n13 --> n16
    n14 --> n24
    n17 --> n16
    n20 --> n15
    n22 --> n24
    n0 --> n20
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

- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Gmail_and_Email_Automation/Auto%20Categorise%20Outlook%20Emails%20with%20AI.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
