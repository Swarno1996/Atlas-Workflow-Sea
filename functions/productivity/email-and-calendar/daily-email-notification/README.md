# Daily Email Notification

Summarizes daily inbox emails using local LLM (Ollama) and sends notifications via Telegram or ntfy.

**Function:** Personal productivity / email and calendar  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** ExecuteCommand, Telegram  
**AI:** none  
**Credentials to create:** none  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Manual Trigger"]):::trig
    n1(["Schedule Trigger"]):::trig
    n2["Fetch Gmail via IMAP"]:::act
    n3[["Parse JSON Output"]]:::code
    n4[["Build Summary Prompt"]]:::code
    n5[["Normalize Summary Message"]]:::code
    n6["Send ntfy Summary"]:::act
    n7["Send Telegram Summary"]:::act
    n8{"Telegram Delivery Failed?"}:::dec
    n9[["Parse Ollama Summary"]]:::code
    n10[["Fix Action Table Layout"]]:::code
    n11[["Prepare Structured Prompt"]]:::code
    n12["Call Ollama Summary API"]:::act
    n13{"Has Urgent Items?"}:::dec
    n0 --> n2
    n1 --> n2
    n2 --> n3
    n3 --> n4
    n4 --> n11
    n11 --> n12
    n12 --> n9
    n9 --> n13
    n13 -->|yes| n5
    n5 --> n10
    n10 --> n7
    n7 --> n8
    n8 -->|yes| n6
    classDef trig fill:#efe5cf,stroke:#2a2018,color:#2a2018
    classDef dec fill:#fff8e8,stroke:#9a2a1c,color:#2a2018
    classDef code fill:#e6efe9,stroke:#2f5d50,color:#1d332c
    classDef store fill:#e9e4f2,stroke:#4b3d78,color:#2a2240
    classDef sub fill:#e3edf5,stroke:#2b4f6e,color:#1c3247
    classDef ai fill:#f6e7e1,stroke:#9a2a1c,color:#3d1a12
    classDef act fill:#ffffff,stroke:#6b5f50,color:#2a2018
```

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Gmail_and_Email_Automation/Daily%20Email%20Notification.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
