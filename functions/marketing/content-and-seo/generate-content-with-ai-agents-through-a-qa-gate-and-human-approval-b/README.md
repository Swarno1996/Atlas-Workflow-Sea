# Generate content with AI agents through a QA gate and human approval before publishing

Takes a list of topics by webhook or weekly schedule, researches, outlines and drafts each with AI, runs the draft through a QA gate in code (length, required sections, sources, banned claims), and sends passing drafts to human approval before they reach Google Docs or the CMS as drafts.

**Function:** Marketing / content and seo  
**Tool:** n8n  
**Trigger:** webhook  
**Apps:** core nodes only  
**AI:** none  
**Credentials to create:** none  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Webhook / weekly schedule: topics"]):::trig
    n1["Config"]:::act
    n2[["One item per topic"]]:::code
    n3["Loop topics"]:::act
    n4["Agent 1 · Research (search API)"]:::act
    n5["Agent 2 · Outline (LLM)"]:::act
    n6["Agent 3 · Draft (LLM)"]:::act
    n7[["Agent 4 · QA gate (deterministic checks)"]]:::code
    n8{"QA passed?"}:::dec
    n9["Human approval (Slack)"]:::act
    n10["Publish as draft (Google Docs / CMS)"]:::act
    n11["Send back with reasons (no publish)"]:::act
    n12[["Run log row"]]:::code
    n13[["Run summary (respond)"]]:::code
    n14(["Error trigger"]):::trig
    n15["Alert ops"]:::act
    n16["Config (errors)"]:::act
    n0 --> n1
    n1 --> n2
    n2 --> n3
    n3 --> n13
    n3 --> n4
    n4 --> n5
    n5 --> n6
    n6 --> n7
    n7 --> n8
    n8 -->|yes| n9
    n8 -->|no| n11
    n9 --> n10
    n10 --> n12
    n11 --> n12
    n12 --> n3
    n14 --> n16
    n16 --> n15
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

- E-06 webhook 'Webhook / weekly schedule: topics' has no authentication; add header auth or verify a signature in code
- E-05 'Agent 1 · Research (search API)' has no timeout
- E-05 'Agent 2 · Outline (LLM)' has no timeout
- E-05 'Agent 3 · Draft (LLM)' has no timeout
- E-05 'Human approval (Slack)' has neither retry nor an error path
- E-05 'Human approval (Slack)' has no timeout
- E-05 'Publish as draft (Google Docs / CMS)' has no timeout
- E-05 'Send back with reasons (no publish)' has neither retry nor an error path

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/Generate%20content%20with%20AI%20agents%20through%20a%20QA%20gate%20and%20human%20approval%20before%20publishing.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
