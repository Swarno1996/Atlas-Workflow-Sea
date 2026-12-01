# Telegram chat with PDF

Allows users to upload a PDF to Telegram and chat with its contents using AI-powered summarization and Q&A.

**Function:** AI building blocks / rag and knowledge  
**Tool:** n8n  
**Trigger:** telegramTrigger  
**Apps:** Telegram  
**AI:** AI nodes, LmChatGroq  
**Credentials to create:** groqApi, openAiApi, pineconeApi, telegramApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Telegram Trigger"]):::trig
    n1>"Embeddings OpenAI"]:::ai
    n2>"Default Data Loader"]:::ai
    n3>"Recursive Character Text Splitter"]:::ai
    n4["Stop and Error"]:::act
    n5>"Question and Answer Chain"]:::ai
    n6>"Vector Store Retriever"]:::ai
    n7>"Pinecone Vector Store1"]:::ai
    n8>"Groq Chat Model"]:::ai
    n9{"Check If is a document"}:::dec
    n10[["Change to application/pdf"]]:::code
    n11["Telegram get File"]:::act
    n12>"Embeddings"]:::ai
    n13["Telegram Response"]:::act
    n14["Telegram Response about Database"]:::act
    n15["Stop and Error1"]:::act
    n16>"Pinecone Vector Store"]:::ai
    n17["Limit to 1"]:::act
    n12 -.-> n7
    n17 --> n14
    n8 -.-> n5
    n0 --> n9
    n1 -.-> n16
    n13 --> n4
    n11 --> n10
    n2 -.-> n16
    n16 --> n17
    n9 -->|yes| n11
    n9 -->|no| n5
    n7 -.-> n6
    n6 -.-> n5
    n10 --> n16
    n5 --> n13
    n14 --> n15
    n3 -.-> n2
    classDef trig fill:#efe5cf,stroke:#2a2018,color:#2a2018
    classDef dec fill:#fff8e8,stroke:#9a2a1c,color:#2a2018
    classDef code fill:#e6efe9,stroke:#2f5d50,color:#1d332c
    classDef store fill:#e9e4f2,stroke:#4b3d78,color:#2a2240
    classDef sub fill:#e3edf5,stroke:#2b4f6e,color:#1c3247
    classDef ai fill:#f6e7e1,stroke:#9a2a1c,color:#3d1a12
    classDef act fill:#ffffff,stroke:#6b5f50,color:#2a2018
```

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Telegram/Telegram%20chat%20with%20PDF.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
