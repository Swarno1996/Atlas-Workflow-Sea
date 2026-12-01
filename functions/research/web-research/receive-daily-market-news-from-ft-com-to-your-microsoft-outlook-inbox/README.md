# 📈 Receive Daily Market News from FT.com to your Microsoft outlook inbox

Extracts financial news from FT.com and delivers daily updates to your Outlook inbox. Automates content extraction and email delivery for timely market insights.

**Function:** Research and intelligence / web research  
**Tool:** n8n  
**Trigger:** scheduleTrigger  
**Apps:** MicrosoftOutlook  
**AI:** AI nodes, Google Gemini  
**Credentials to create:** googlePalmApi, microsoftOutlookOAuth2Api  
**Checked:** lint and import

```mermaid
flowchart LR
    n0["Extract specific content"]:::act
    n1["Get financial news online"]:::act
    n2(["Schedule Trigger"]):::trig
    n3>"Google Gemini Chat Model"]:::ai
    n4["Gather the elements"]:::act
    n5>"AI Agent"]:::ai
    n6["Send the summary by e-mail"]:::act
    n5 --> n6
    n2 --> n1
    n4 --> n5
    n0 --> n4
    n3 -.-> n5
    n1 --> n0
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

- E-05 'Get financial news online' has neither retry nor an error path
- E-05 'Get financial news online' has no timeout
- E-04 'Google Gemini Chat Model' carries a credential id from another instance; reselect it after import
- E-04 'Send the summary by e-mail' carries a credential id from another instance; reselect it after import
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Gmail_and_Email_Automation/%F0%9F%93%88%20Receive%20Daily%20Market%20News%20from%20FT.com%20to%20your%20Microsoft%20outlook%20inbox.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
