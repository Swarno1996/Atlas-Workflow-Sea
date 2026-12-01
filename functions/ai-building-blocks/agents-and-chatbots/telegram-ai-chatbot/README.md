# Telegram AI Chatbot

A general-purpose AI chatbot template for Telegram that can be customized for various use cases.

**Function:** AI building blocks / agents and chatbots  
**Tool:** n8n  
**Trigger:** telegramTrigger  
**Apps:** OpenAI, Telegram  
**AI:** none  
**Credentials to create:** openAiApi, telegramApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Telegram Trigger"]):::trig
    n1{"CheckCommand"}:::dec
    n2["Settings"]:::act
    n3["Chat_mode"]:::act
    n4["Greeting"]:::act
    n5["Text reply"]:::act
    n6["Send Typing action"]:::act
    n7["Merge"]:::act
    n8["Create an image"]:::act
    n9["Send error message"]:::act
    n10["Send image"]:::act
    n11["PreProcessing"]:::act
    n7 --> n1
    n4 --> n5
    n2 --> n6
    n2 --> n7
    n3 --> n5
    n1 -->|other| n3
    n1 -->|other| n4
    n1 -->|other| n8
    n1 -->|other| n9
    n11 --> n2
    n8 --> n10
    n0 --> n11
    n6 --> n7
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

- E-04 'Telegram Trigger' carries a credential id from another instance; reselect it after import
- E-04 'Chat_mode' carries a credential id from another instance; reselect it after import
- E-04 'Greeting' carries a credential id from another instance; reselect it after import
- E-04 'Text reply' carries a credential id from another instance; reselect it after import
- E-04 'Send Typing action' carries a credential id from another instance; reselect it after import
- E-04 'Create an image' carries a credential id from another instance; reselect it after import
- E-04 'Send error message' carries a credential id from another instance; reselect it after import
- E-04 'Send image' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Telegram/Telegram%20AI%20Chatbot.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
