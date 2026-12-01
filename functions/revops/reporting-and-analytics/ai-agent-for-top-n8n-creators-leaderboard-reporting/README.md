# 🤖🧑‍💻 AI Agent for Top n8n Creators Leaderboard Reporting

AI Agent for n8n Creator Leaderboard Stats https://github.com/teds-tech-talks/n8n-community-leaderboard Tool Call for n8n Creators Stats https://docs.n8n.io/integrations/builtin/cluster-nodes/sub-nodes/n8n-nodes-langchain.toolworkflow/ Open

**Function:** Revenue operations and data / reporting and analytics  
**Tool:** n8n  
**Trigger:** executeWorkflowTrigger  
**Apps:** Gmail, Google Drive, ReadWriteFile, Telegram  
**AI:** AI nodes, Google Gemini, OpenAI  
**Credentials to create:** gmailOAuth2, googleDriveOAuth2Api, googlePalmApi, openAiApi, telegramApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0["stats_aggregate_creators"]:::act
    n1["stats_aggregate_workflows"]:::act
    n2["Global Variables"]:::act
    n3["Parse Workflow Data"]:::act
    n4["Parse Creators Data"]:::act
    n5["Aggregate"]:::act
    n6>"gpt-4o-mini"]:::ai
    n7(["When Executed by Another Workflow"]):::trig
    n8>"Workflow Tool"]:::ai
    n9["creator-summary"]:::act
    n10["Workflow Response"]:::act
    n11["Save creator-summary.md"]:::act
    n12["Creators Data"]:::act
    n13["Workflows Data"]:::act
    n14["Merge Creators & Workflows"]:::act
    n15["Split Out Creators"]:::act
    n16["Split Out Workflows"]:::act
    n17["Sort By Top Weekly Creator Inserts"]:::act
    n18["Sort By Top Weekly Workflow Inserts"]:::act
    n19(["Schedule Trigger"]):::trig
    n20["Take Top 10 Creators"]:::act
    n21["Take Top 50 Workflows"]:::act
    n22["Google Drive"]:::act
    n23["Convert Markdown to HTML"]:::act
    n24>"n8n Creators Stats Agent"]:::ai
    n25>"Google Gemini Chat Model"]:::ai
    n26>"Create Top 10 Workflows List"]:::ai
    n27["Convert Top 10 Markdown to HTML"]:::act
    n28["Gmail Creators & Workflows Report"]:::act
    n29["Telegram Top 10 Workflows List"]:::act
    n30["Gmail Top 10 Workflows List"]:::act
    n5 --> n10
    n6 -.-> n24
    n12 --> n14
    n8 -.-> n24
    n13 --> n14
    n9 --> n11
    n2 --> n0
    n2 --> n1
    n19 --> n24
    n15 --> n17
    n4 --> n15
    n3 --> n16
    n16 --> n18
    n20 --> n12
    n21 --> n13
    n23 --> n28
    n25 -.-> n26
    n24 --> n9
    n24 --> n22
    n24 --> n23
    n24 --> n26
    n0 --> n4
    n1 --> n3
    n14 --> n5
    n26 --> n27
    n26 --> n29
    n27 --> n30
    n7 --> n2
    n17 --> n20
    n18 --> n21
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

- E-05 'stats_aggregate_creators' has neither retry nor an error path
- E-05 'stats_aggregate_creators' has no timeout
- E-05 'stats_aggregate_workflows' has neither retry nor an error path
- E-05 'stats_aggregate_workflows' has no timeout
- E-04 'gpt-4o-mini' carries a credential id from another instance; reselect it after import
- E-04 'Google Drive' carries a credential id from another instance; reselect it after import
- E-04 'Google Gemini Chat Model' carries a credential id from another instance; reselect it after import
- E-04 'Gmail Creators & Workflows Report' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/%F0%9F%A4%96%F0%9F%A7%91_%F0%9F%92%BB%20AI%20Agent%20for%20Top%20n8n%20Creators%20Leaderboard%20Reporting.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
