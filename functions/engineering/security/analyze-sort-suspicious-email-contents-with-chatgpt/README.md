# Analyze & Sort Suspicious Email Contents with ChatGPT

Analyzes suspicious emails using ChatGPT, classifies them, and can generate screenshots for review. Helps identify and sort potentially dangerous emails.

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
    n8>"Analyze Email with ChatGPT"]:::ai
    n9["Create Potentially Malicious Ticket"]:::act
    n10["Create Potentially Benign Ticket"]:::act
    n11[["Rename Screenshot"]]:::code
    n12["Set Jira ID"]:::act
    n13["Upload Screenshot of Email to Jira"]:::act
    n14["Upload Email Body to Jira"]:::act
    n15["Convert Email Body to File"]:::act
    n16["Set Email Variables"]:::act
    n17[["Rename Email Body Screenshot"]]:::code
    n18{"Check if Malicious"}:::dec
    n12 --> n11
    n0 --> n5
    n7 --> n4
    n2 --> n3
    n11 --> n13
    n18 -->|yes| n9
    n18 -->|no| n10
    n3 --> n8
    n16 --> n15
    n5 --> n16
    n4 --> n16
    n1 --> n6
    n6 --> n7
    n8 --> n18
    n15 --> n2
    n17 --> n14
    n10 --> n12
    n13 --> n17
    n9 --> n12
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

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Gmail_and_Email_Automation/Analyze%20%26%20Sort%20Suspicious%20Email%20Contents%20with%20ChatGPT.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
