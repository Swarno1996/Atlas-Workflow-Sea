# Open Deep Research - AI-Powered Autonomous Research Workflow

SerpAPI Setup Instructions 1. Obtain your API key from https://serpapi.com/manage-api-key.

**Function:** Research and intelligence / web research  
**Tool:** n8n  
**Trigger:** chatTrigger  
**Apps:** core nodes only  
**AI:** AI nodes, LmChatOpenRouter  
**Credentials to create:** httpHeaderAuth, openRouterApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Chat Message Trigger"]):::trig
    n1>"Generate Search Queries using LLM"]:::ai
    n2>"LLM Response Provider (OpenRouter)"]:::ai
    n3[["Parse and Chunk JSON Data"]]:::code
    n4["Perform SerpAPI Search Request"]:::act
    n5["Perform Jina AI Analysis Request"]:::act
    n6[["Format SerpAPI Organic Results"]]:::code
    n7>"Extract Relevant Context via LLM"]:::ai
    n8>"Generate Comprehensive Research Report"]:::ai
    n9["Split Data for SerpAPI Batching"]:::act
    n10["Split Data for Jina AI Batching"]:::act
    n11>"LLM Memory Buffer (Input Context)"]:::ai
    n12>"LLM Memory Buffer (Report Context)"]:::ai
    n13>"Fetch Wikipedia Information"]:::ai
    n0 --> n1
    n3 --> n9
    n13 -.-> n8
    n6 --> n10
    n4 --> n9
    n10 --> n7
    n10 --> n5
    n9 --> n6
    n9 --> n4
    n7 --> n8
    n5 --> n10
    n1 --> n3
    n11 -.-> n7
    n12 -.-> n8
    n2 -.-> n1
    n2 -.-> n7
    n2 -.-> n8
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

- E-04 'LLM Response Provider (OpenRouter)' carries a credential id from another instance; reselect it after import
- E-05 'Perform SerpAPI Search Request' has neither retry nor an error path
- E-05 'Perform SerpAPI Search Request' has no timeout
- E-04 'Perform Jina AI Analysis Request' carries a credential id from another instance; reselect it after import
- E-05 'Perform Jina AI Analysis Request' has neither retry nor an error path
- E-05 'Perform Jina AI Analysis Request' has no timeout

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/AI_Research_RAG_and_Data_Analysis/Open%20Deep%20Research%20-%20AI-Powered%20Autonomous%20Research%20Workflow.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
