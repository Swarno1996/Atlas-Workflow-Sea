# HR & IT Helpdesk Chatbot with Audio Transcription

HR & IT Helpdesk Chatbot with Audio Transcription. See the sticky notes in the workflow for setup.

**Function:** Operations, HR and finance / hr and recruiting  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** Telegram  
**AI:** AI nodes, OpenAI  
**Credentials to create:** openAiApi, postgres, telegramApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When clicking ‘Test workflow’"]):::trig
    n1["HTTP Request"]:::act
    n2["Extract from File"]:::act
    n3>"Create HR Policies"]:::ai
    n4>"Embeddings OpenAI"]:::ai
    n5>"Default Data Loader"]:::ai
    n6>"Recursive Character Text Splitter"]:::ai
    n7(["Telegram Trigger"]):::trig
    n8{"Verify Message Type"}:::dec
    n9>"OpenAI"]:::ai
    n10["Telegram1"]:::act
    n11["Unsupported Message Type"]:::act
    n12>"AI Agent"]:::ai
    n13>"OpenAI Chat Model"]:::ai
    n14>"Postgres Chat Memory"]:::ai
    n15>"Answer questions with a vector store"]:::ai
    n16>"Postgres PGVector Store"]:::ai
    n17>"OpenAI Chat Model1"]:::ai
    n18>"Embeddings OpenAI1"]:::ai
    n19["Telegram"]:::act
    n20["Edit Fields"]:::act
    n9 --> n12
    n12 --> n19
    n10 --> n9
    n20 --> n12
    n1 --> n2
    n7 --> n8
    n4 -.-> n3
    n2 --> n3
    n13 -.-> n12
    n18 -.-> n16
    n17 -.-> n15
    n5 -.-> n3
    n8 -->|Text| n20
    n8 -->|Audio| n10
    n8 -->|other| n11
    n14 -.-> n12
    n16 -.-> n15
    n6 -.-> n5
    n0 --> n1
    n15 -.-> n12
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

- E-05 'HTTP Request' has neither retry nor an error path
- E-05 'HTTP Request' has no timeout
- E-04 'Create HR Policies' carries a credential id from another instance; reselect it after import
- E-04 'Embeddings OpenAI' carries a credential id from another instance; reselect it after import
- E-04 'Telegram Trigger' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI' carries a credential id from another instance; reselect it after import
- E-04 'Telegram1' carries a credential id from another instance; reselect it after import
- E-04 'Unsupported Message Type' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/HR_and_Recruitment/HR%20%26%20IT%20Helpdesk%20Chatbot%20with%20Audio%20Transcription.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
