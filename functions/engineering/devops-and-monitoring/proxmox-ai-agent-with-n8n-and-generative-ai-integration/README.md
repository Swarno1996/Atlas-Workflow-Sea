# Proxmox AI Agent with n8n and Generative AI Integration

API Key for Proxmox Create Credentails ensure to create credentials in Proxmox Data Center as API Key and then create credentails.

**Function:** Engineering, IT and security / devops and monitoring  
**Tool:** n8n  
**Trigger:** chatTrigger  
**Apps:** Gmail, Telegram  
**AI:** AI nodes, Google Gemini  
**Credentials to create:** gmailOAuth2, googlePalmApi, httpHeaderAuth, telegramApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0["HTTP Request1"]:::act
    n1>"Proxmox API Documentation"]:::ai
    n2>"Auto-fixing Output Parser"]:::ai
    n3>"Google Gemini Chat Model1"]:::ai
    n4>"Structured Output Parser"]:::ai
    n5>"Proxmox"]:::ai
    n6["HTTP Request"]:::act
    n7>"Google Gemini Chat Model2"]:::ai
    n8(["When chat message received"]):::trig
    n9(["Telegram Trigger"]):::trig
    n10(["Gmail Trigger"]):::trig
    n11(["Webhook"]):::trig
    n12>"Proxmox API Wiki"]:::ai
    n13[["Structure Response"]]:::code
    n14[["Structgure Response from Proxmox"]]:::code
    n15[["Format Response and Hide Sensitive Data"]]:::code
    n16{"If"}:::dec
    n17["HTTP Request2"]:::act
    n18["Merge"]:::act
    n19["HTTP Request3"]:::act
    n20>"Google Gemini Chat Model"]:::ai
    n21>"AI Agent1"]:::ai
    n22{"If1"}:::dec
    n23["HTTP Request4"]:::act
    n24["Merge1"]:::act
    n25>"AI Agent"]:::ai
    n26{"Switch"}:::dec
    n16 -->|yes| n0
    n16 -->|no| n17
    n22 -->|yes| n19
    n22 -->|no| n23
    n18 --> n14
    n24 --> n14
    n26 -->|GET| n6
    n26 -->|POST| n16
    n26 -->|DELETE| n22
    n5 -.-> n25
    n25 --> n26
    n6 --> n13
    n0 --> n18
    n17 --> n18
    n19 --> n24
    n23 --> n24
    n12 -.-> n25
    n13 --> n21
    n20 -.-> n25
    n4 -.-> n2
    n2 -.-> n25
    n3 -.-> n2
    n7 -.-> n21
    n1 -.-> n25
    n8 --> n25
    n14 --> n15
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

- E-04 'HTTP Request1' carries a credential id from another instance; reselect it after import
- E-05 'HTTP Request1' has neither retry nor an error path
- E-05 'HTTP Request1' has no timeout
- E-04 'Google Gemini Chat Model1' carries a credential id from another instance; reselect it after import
- E-04 'Proxmox' carries a credential id from another instance; reselect it after import
- E-04 'HTTP Request' carries a credential id from another instance; reselect it after import
- E-05 'HTTP Request' has neither retry nor an error path
- E-05 'HTTP Request' has no timeout

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/Proxmox%20AI%20Agent%20with%20n8n%20and%20Generative%20AI%20Integration.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
