# Run month end close checks and send a management pack with AI commentary

Pulls this month's and last month's trial balance, runs seven close checks against a materiality figure, builds the P&L against last month, drafts the commentary with an AI step and distributes the management pack, or blocks the close and sends the failed checks instead.

**Function:** Operations, HR and finance / finance  
**Tool:** n8n  
**Trigger:** scheduleTrigger  
**Apps:** core nodes only  
**AI:** none  
**Credentials to create:** none  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Schedule: 2nd working day 08:00"]):::trig
    n1(["Webhook: run close now"]):::trig
    n2["Config"]:::act
    n3["Accounting: trial balance"]:::act
    n4["Accounting: prior period"]:::act
    n5["Accounting: close checks"]:::act
    n6["Merge sources"]:::act
    n7[["Run close checks"]]:::code
    n8["AI: draft commentary"]:::act
    n9[["Assemble pack"]]:::code
    n10["Render management pack (xlsx)"]:::act
    n11{"Any check failed?"}:::dec
    n12["Slack: close blocked, owners tagged"]:::act
    n13["Slack: pack ready"]:::act
    n14["Email pack to owner"]:::act
    n15[["Run summary"]]:::code
    n16["Respond 200 (close run)"]:::act
    n17(["Error trigger"]):::trig
    n18["Config (errors)"]:::act
    n19["Alert ops (Slack)"]:::act
    n0 --> n2
    n1 --> n2
    n2 --> n3
    n2 --> n4
    n2 --> n5
    n3 --> n6
    n4 --> n6
    n5 --> n6
    n6 --> n7
    n7 --> n8
    n8 --> n9
    n9 --> n10
    n10 --> n11
    n11 -->|yes| n12
    n11 -->|no| n13
    n12 --> n15
    n13 --> n14
    n14 --> n15
    n15 --> n16
    n17 --> n18
    n18 --> n19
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

- E-06 webhook 'Webhook: run close now' has no authentication; add header auth or verify a signature in code
- E-05 'Accounting: trial balance' has no timeout
- E-05 'Accounting: prior period' has no timeout
- E-05 'Accounting: close checks' has no timeout
- E-05 'AI: draft commentary' has no timeout
- E-05 'Render management pack (xlsx)' has no timeout
- E-05 'Slack: close blocked, owners tagged' has no timeout
- E-05 'Slack: pack ready' has no timeout

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Other_Integrations_and_Use_Cases/Run%20month%20end%20close%20checks%20and%20send%20a%20management%20pack%20with%20AI%20commentary.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
