# MongoDB AI Agent - Intelligent Movie Recommendations

This workflow creates an AI agent that provides intelligent movie recommendations by interacting with a MongoDB database, using aggregation pipelines to fetch relevant movie data.

**Function:** AI building blocks / agents and chatbots  
**Tool:** n8n  
**Trigger:** chatTrigger  
**Apps:** MongoDb  
**AI:** AI nodes, OpenAI  
**Credentials to create:** mongoDb, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0>"OpenAI Chat Model"]:::ai
    n1["MongoDBAggregate"]:::act
    n2>"Window Buffer Memory"]:::ai
    n3(["When chat message received"]):::trig
    n4>"insertFavorite"]:::ai
    n5>"AI Agent - Movie Recommendation"]:::ai
    n4 -.-> n5
    n1 -.-> n5
    n0 -.-> n5
    n2 -.-> n5
    n3 --> n5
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

- E-04 'OpenAI Chat Model' carries a credential id from another instance; reselect it after import
- E-04 'MongoDBAggregate' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Database_and_Storage/MongoDB%20AI%20Agent%20-%20Intelligent%20Movie%20Recommendations.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
