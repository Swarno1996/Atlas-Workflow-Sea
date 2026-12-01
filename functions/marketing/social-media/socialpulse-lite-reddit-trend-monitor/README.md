# SocialPulse Lite - Reddit Trend Monitor

Monitors Reddit subreddits for trending topics and analyzes them with OpenAI. Saves insights to Google Sheets for tracking emerging trends.

**Function:** Marketing / social media  
**Tool:** n8n  
**Trigger:** scheduleTrigger  
**Apps:** Google Sheets, OpenAI  
**AI:** none  
**Credentials to create:** googleSheetsOAuth2Api  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Run Daily (9 AM)"]):::trig
    n1["Reddit: Fetch Posts"]:::act
    n2[["Parse & Rank Posts"]]:::code
    n3["AI: Quick Analysis"]:::act
    n4[["Merge Results"]]:::code
    n5["Log to Sheets"]:::act
    n0 --> n1
    n1 --> n2
    n2 --> n3
    n3 --> n4
    n4 --> n5
    classDef trig fill:#efe5cf,stroke:#2a2018,color:#2a2018
    classDef dec fill:#fff8e8,stroke:#9a2a1c,color:#2a2018
    classDef code fill:#e6efe9,stroke:#2f5d50,color:#1d332c
    classDef store fill:#e9e4f2,stroke:#4b3d78,color:#2a2240
    classDef sub fill:#e3edf5,stroke:#2b4f6e,color:#1c3247
    classDef ai fill:#f6e7e1,stroke:#9a2a1c,color:#3d1a12
    classDef act fill:#ffffff,stroke:#6b5f50,color:#2a2018
```

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/AI_Research_RAG_and_Data_Analysis/SocialPulse%20Lite%20-%20Reddit%20Trend%20Monitor.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
