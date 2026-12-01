# Disk Space Watchdog with Tiered Thresholds

Check disk usage over SSH on a schedule, warn at 80% and 90%, and alert only when a mountpoint changes level - no repeated alerts for the same full disk. Telegram with e-mail fallback.

**Function:** Engineering, IT and security / devops and monitoring  
**Tool:** n8n  
**Trigger:** scheduleTrigger  
**Apps:** EmailSend, Ssh, Telegram  
**AI:** none  
**Credentials to create:** smtp, telegramApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Schedule Trigger"]):::trig
    n1["Check Disk Usage (SSH)"]:::act
    n2[["Parse & Evaluate"]]:::code
    n3{"Any alerts?"}:::dec
    n4["Send Telegram Alert"]:::act
    n5["Send Email Fallback"]:::act
    n0 --> n1
    n1 --> n2
    n2 --> n3
    n4 --> n5
    n3 -->|yes| n4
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

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/devops/disk-space-watchdog.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
