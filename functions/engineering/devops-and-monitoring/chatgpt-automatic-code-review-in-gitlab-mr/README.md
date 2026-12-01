# ChatGPT Automatic Code Review in Gitlab MR

Automates code reviews in GitLab merge requests using ChatGPT.

**Function:** Engineering, IT and security / devops and monitoring  
**Tool:** n8n  
**Trigger:** webhook  
**Apps:** core nodes only  
**AI:** AI nodes, OpenAI  
**Credentials to create:** openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Webhook"]):::trig
    n1[["Code"]]:::code
    n2["Split Out1"]:::act
    n3>"OpenAI Chat Model1"]:::ai
    n4["Get Changes1"]:::act
    n5{"Skip File Change1"}:::dec
    n6[["Parse Last Diff Line1"]]:::code
    n7["Post Discussions1"]:::act
    n8{"Need Review1"}:::dec
    n9>"Basic LLM Chain1"]:::ai
    n1 --> n9
    n0 --> n8
    n2 --> n5
    n4 --> n2
    n8 -->|yes| n4
    n9 --> n7
    n5 -->|yes| n6
    n3 -.-> n9
    n6 --> n1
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

- E-06 webhook 'Webhook' has no authentication; add header auth or verify a signature in code
- E-05 'Get Changes1' has neither retry nor an error path
- E-05 'Get Changes1' has no timeout
- E-05 'Post Discussions1' has neither retry nor an error path
- E-05 'Post Discussions1' has no timeout
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Other_Integrations_and_Use_Cases/ChatGPT%20Automatic%20Code%20Review%20in%20Gitlab%20MR.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
