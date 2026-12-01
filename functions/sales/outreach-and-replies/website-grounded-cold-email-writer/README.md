# Website-Grounded Cold Email Writer

Fetches each lead's real website, extracts the page text, and writes a personalized cold email grounded only in that content. Flags thin or broken sites for human review instead of inventing facts.

**Function:** Sales / outreach and replies  
**Tool:** n8n  
**Trigger:** formTrigger  
**Apps:** core nodes only  
**AI:** AI nodes, OpenAI  
**Credentials to create:** openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Lead Form"]):::trig
    n1["Fetch Website"]:::act
    n2["Extract Site Text"]:::act
    n3>"Write Email"]:::ai
    n4>"Chat Model"]:::ai
    n5["Show Result"]:::act
    n0 --> n1
    n1 --> n2
    n2 --> n3
    n3 --> n5
    n4 -.-> n3
    classDef trig fill:#efe5cf,stroke:#2a2018,color:#2a2018
    classDef dec fill:#fff8e8,stroke:#9a2a1c,color:#2a2018
    classDef code fill:#e6efe9,stroke:#2f5d50,color:#1d332c
    classDef store fill:#e9e4f2,stroke:#4b3d78,color:#2a2240
    classDef sub fill:#e3edf5,stroke:#2b4f6e,color:#1c3247
    classDef ai fill:#f6e7e1,stroke:#9a2a1c,color:#3d1a12
    classDef act fill:#ffffff,stroke:#6b5f50,color:#2a2018
```

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Gmail_and_Email_Automation/Website-Grounded%20Cold%20Email%20Writer.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
