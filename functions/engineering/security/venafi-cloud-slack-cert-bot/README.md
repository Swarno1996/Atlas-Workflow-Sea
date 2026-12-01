# Venafi Cloud Slack Cert Bot

Provides a Slack bot that interacts with Venafi Cloud for certificate management, allowing users to check certificate status, receive alerts, or request certificate actions via Slack.

**Function:** Engineering, IT and security / security  
**Tool:** n8n  
**Trigger:** webhook  
**Apps:** Slack, VenafiTlsProtectCloud  
**AI:** AI nodes  
**Credentials to create:** openAiApi, slackApi, venafiTlsProtectCloudApi, virusTotalApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0["Venafi TLS Protect Cloud"]:::act
    n1["Parse Webhook"]:::act
    n2["Close Modal Popup"]:::act
    n3["Respond to Slack Webhook - Vulnerability"]:::act
    n4["Venafi Request Certificate"]:::act
    n5["Extract Fields"]:::act
    n6["Get Slack User ID"]:::act
    n7[/"Translate Slack User ID to Email"/]:::sub
    n8["VirusTotal HTTP Request"]:::act
    n9["Summarize output to save on tokens"]:::act
    n10{"Auto Issue Certificate Based on 0 Malicious Reports"}:::dec
    n11["Auto Issue Certificate"]:::act
    n12["Generate Report For Manual Approval"]:::act
    n13["Get Slack Team ID"]:::act
    n14[/"Execute Workflow"/]:::sub
    n15["Merge User and Team Data"]:::act
    n16>"OpenAI"]:::ai
    n17["Merge Requestor and VT Data"]:::act
    n18["Send Auto Generated Confirmation"]:::act
    n19["Send Message Request for Manual Approval"]:::act
    n20{"Route Message"}:::dec
    n21["Venafi TLS Protect Cloud1"]:::act
    n22["Send Auto Generated Confirmation1"]:::act
    n23["Manual Issue Certificate"]:::act
    n24(["Webhook"]):::trig
    n25["Respond to webhook success"]:::act
    n16 --> n19
    n24 --> n1
    n1 --> n20
    n20 -->|Request Modal| n3
    n20 -->|Submit Data| n2
    n20 -->|Block Actions| n25
    n5 --> n8
    n14 --> n15
    n2 --> n5
    n2 --> n6
    n2 --> n13
    n13 --> n14
    n6 --> n7
    n11 --> n0
    n8 --> n9
    n23 --> n21
    n15 --> n17
    n0 --> n18
    n21 --> n22
    n25 --> n23
    n17 --> n10
    n7 --> n15
    n9 --> n17
    n12 --> n16
    n3 --> n4
    n10 -->|yes| n11
    n10 -->|no| n12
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

- E-04 'Venafi TLS Protect Cloud' carries a credential id from another instance; reselect it after import
- E-04 'Venafi Request Certificate' carries a credential id from another instance; reselect it after import
- E-05 'Venafi Request Certificate' has neither retry nor an error path
- E-05 'Venafi Request Certificate' has no timeout
- E-04 'VirusTotal HTTP Request' carries a credential id from another instance; reselect it after import
- E-05 'VirusTotal HTTP Request' has neither retry nor an error path
- E-05 'VirusTotal HTTP Request' has no timeout
- E-04 'OpenAI' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Slack/Venafi%20Cloud%20Slack%20Cert%20Bot.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
