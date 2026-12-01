# AI agent that can scrape webpages

AI agent for web scraping.

**Function:** Research and intelligence / web research  
**Tool:** n8n  
**Trigger:** manualChatTrigger  
**Apps:** core nodes only  
**AI:** AI nodes, OpenAI  
**Credentials to create:** openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["On new manual Chat Message"]):::trig
    n1>"OpenAI Chat Model"]:::ai
    n2["HTTP Request"]:::act
    n3["Exctract HTML Body"]:::act
    n4{"Is error?"}:::dec
    n5["Stringify error message"]:::act
    n6(["Execute Workflow Trigger"]):::trig
    n7["Remove extra tags"]:::act
    n8["Simplify output"]:::act
    n9{"Simplify?"}:::dec
    n10["QUERY_PARAMS"]:::act
    n11["CONFIG"]:::act
    n12>"ReAct AI Agent"]:::ai
    n13["Convert to Markdown"]:::act
    n14["Send Page Content"]:::act
    n15>"HTTP_Request_Tool"]:::ai
    n11 --> n2
    n4 -->|yes| n5
    n4 -->|no| n3
    n9 -->|yes| n8
    n9 -->|no| n13
    n2 --> n4
    n10 --> n11
    n8 --> n13
    n15 -.-> n12
    n1 -.-> n12
    n7 --> n9
    n3 --> n7
    n13 --> n14
    n6 --> n10
    n0 --> n12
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
- E-05 'HTTP Request' has no timeout

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/AI%20agent%20that%20can%20scrape%20webpages.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
