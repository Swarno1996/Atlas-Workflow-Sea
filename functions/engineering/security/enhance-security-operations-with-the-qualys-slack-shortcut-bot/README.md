# Enhance Security Operations with the Qualys Slack Shortcut Bot!

Creates a Slack shortcut bot for Qualys to enhance security operations, allowing users to trigger actions like creating reports or starting vulnerability scans directly from Slack.

**Function:** Engineering, IT and security / security  
**Tool:** n8n  
**Trigger:** webhook  
**Apps:** core nodes only  
**AI:** none  
**Credentials to create:** slackApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0["Parse Webhook"]:::act
    n1[/"Qualys Create Report"/]:::sub
    n2["Required Report Variables"]:::act
    n3[/"Qualys Start Vulnerability Scan"/]:::sub
    n4["Scan Report Task Modal"]:::act
    n5["Vuln Scan Modal"]:::act
    n6{"Route Message"}:::dec
    n7["Required Scan Variables"]:::act
    n8{"Route Submission"}:::dec
    n9["Close Modal Popup"]:::act
    n10(["Webhook"]):::trig
    n11["Respond to Slack Webhook - Vulnerability"]:::act
    n12["Respond to Slack Webhook - Report"]:::act
    n10 --> n0
    n0 --> n6
    n6 -->|Vuln Scan Modal| n11
    n6 -->|Scan Report Modal| n12
    n6 -->|Process Submission| n9
    n8 -->|Vuln Scan| n7
    n8 -->|Scan Report| n2
    n9 --> n8
    n7 --> n3
    n2 --> n1
    n12 --> n4
    n11 --> n5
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

- E-04 'Scan Report Task Modal' carries a credential id from another instance; reselect it after import
- E-05 'Scan Report Task Modal' has neither retry nor an error path
- E-05 'Scan Report Task Modal' has no timeout
- E-04 'Vuln Scan Modal' carries a credential id from another instance; reselect it after import
- E-05 'Vuln Scan Modal' has neither retry nor an error path
- E-05 'Vuln Scan Modal' has no timeout
- E-06 webhook 'Webhook' has no authentication; add header auth or verify a signature in code
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Slack/Enhance%20Security%20Operations%20with%20the%20Qualys%20Slack%20Shortcut%20Bot%21.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
