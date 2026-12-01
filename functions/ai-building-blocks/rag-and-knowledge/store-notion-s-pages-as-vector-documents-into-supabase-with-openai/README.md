# Store Notion's Pages as Vector Documents into Supabase with OpenAI

Automates storing Notion pages as vector documents in a Supabase database, using OpenAI to generate embeddings for the content.

**Function:** AI building blocks / rag and knowledge  
**Tool:** n8n  
**Trigger:** notionTrigger  
**Apps:** Notion  
**AI:** AI nodes  
**Credentials to create:** none  
**Checked:** lint and import

```mermaid
flowchart LR
    n0>"Embeddings OpenAI"]:::ai
    n1>"Token Splitter"]:::ai
    n2(["Notion - Page Added Trigger"]):::trig
    n3["Notion - Retrieve Page Content"]:::act
    n4["Filter Non-Text Content"]:::act
    n5["Summarize - Concatenate Notion's blocks content"]:::act
    n6>"Create metadata and load content"]:::ai
    n7>"Supabase Vector Store"]:::ai
    n1 -.-> n6
    n0 -.-> n7
    n4 --> n5
    n2 --> n3
    n3 --> n4
    n6 -.-> n7
    n5 --> n7
    classDef trig fill:#efe5cf,stroke:#2a2018,color:#2a2018
    classDef dec fill:#fff8e8,stroke:#9a2a1c,color:#2a2018
    classDef code fill:#e6efe9,stroke:#2f5d50,color:#1d332c
    classDef store fill:#e9e4f2,stroke:#4b3d78,color:#2a2240
    classDef sub fill:#e3edf5,stroke:#2b4f6e,color:#1c3247
    classDef ai fill:#f6e7e1,stroke:#9a2a1c,color:#3d1a12
    classDef act fill:#ffffff,stroke:#6b5f50,color:#2a2018
```

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Notion/Store%20Notion_s%20Pages%20as%20Vector%20Documents%20into%20Supabase%20with%20OpenAI.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
