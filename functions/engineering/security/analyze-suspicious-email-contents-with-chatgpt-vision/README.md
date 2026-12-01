# Analyze Suspicious Email Contents with ChatGPT Vision

Uses both text and image analysis (ChatGPT Vision) to evaluate suspicious emails. Extracts screenshots, analyzes headers and content, and flags phishing attempts.

**Function:** Engineering, IT and security / security  
**Tool:** n8n  
**Trigger:** gmailTrigger  
**Apps:** Gmail, Jira, MicrosoftOutlook  
**AI:** AI nodes  
**Credentials to create:** gmailOAuth2, httpBasicAuth, jiraSoftwareCloudApi, microsoftOutlookOAuth2Api, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Gmail Trigger"]):::trig
    n1(["Microsoft Outlook Trigger"]):::trig
    n2["Screenshot HTML"]:::act
    n3["Retrieve Screenshot"]:::act
    n4["Set Outlook Variables"]:::act
    n5["Set Gmail Variables"]:::act
    n6["Retrieve Headers of Email"]:::act
    n7[["Format Headers"]]:::code
    n8["Set Email Variables"]:::act
    n9>"ChatGPT Analysis"]:::ai
    n10["Create Jira Ticket"]:::act
    n11[["Rename Screenshot"]]:::code
    n12["Upload Screenshot of Email to Jira"]:::act
    n0 --> n5
    n7 --> n4
    n2 --> n3
    n9 --> n10
    n11 --> n12
    n10 --> n11
    n3 --> n9
    n8 --> n2
    n5 --> n8
    n4 --> n8
    n1 --> n6
    n6 --> n7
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

- E-04 'Gmail Trigger' carries a credential id from another instance; reselect it after import
- E-04 'Microsoft Outlook Trigger' carries a credential id from another instance; reselect it after import
- E-04 'Screenshot HTML' carries a credential id from another instance; reselect it after import
- E-05 'Screenshot HTML' has neither retry nor an error path
- E-05 'Screenshot HTML' has no timeout
- E-04 'Retrieve Screenshot' carries a credential id from another instance; reselect it after import
- E-05 'Retrieve Screenshot' has neither retry nor an error path
- E-05 'Retrieve Screenshot' has no timeout

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Gmail_and_Email_Automation/Analyze%20Suspicious%20Email%20Contents%20with%20ChatGPT%20Vision.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
