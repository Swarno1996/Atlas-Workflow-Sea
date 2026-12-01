# Telegram AI bot assistant: ready-made template for voice & text messages

Ready-made assistant bot handling both voice and text input, leveraging AI for smart conversational responses in Telegram.

**Function:** AI building blocks / agents and chatbots  
**Tool:** n8n  
**Trigger:** telegramTrigger  
**Apps:** Telegram  
**AI:** AI nodes, OpenAI  
**Credentials to create:** openAiApi, telegramApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0>"OpenAI Chat Model"]:::ai
    n1>"Window Buffer Memory"]:::ai
    n2["Correct errors"]:::act
    n3(["Listen for incoming events"]):::trig
    n4["Download voice file"]:::act
    n5["Combine content and set properties"]:::act
    n6["Send final reply"]:::act
    n7["Send error message"]:::act
    n8>"Convert audio to text"]:::ai
    n9["Send Typing action"]:::act
    n10>"AI Agent"]:::ai
    n11{"Determine content type"}:::dec
    n10 --> n6
    n6 --> n2
    n0 -.-> n10
    n4 --> n8
    n1 -.-> n10
    n8 --> n5
    n11 -->|Text| n5
    n11 -->|Voice| n4
    n11 -->|other| n7
    n3 --> n11
    n3 --> n9
    n5 --> n10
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
- E-04 'Correct errors' carries a credential id from another instance; reselect it after import
- E-04 'Listen for incoming events' carries a credential id from another instance; reselect it after import
- E-04 'Download voice file' carries a credential id from another instance; reselect it after import
- E-04 'Send final reply' carries a credential id from another instance; reselect it after import
- E-04 'Send error message' carries a credential id from another instance; reselect it after import
- E-04 'Convert audio to text' carries a credential id from another instance; reselect it after import
- E-04 'Send Typing action' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Telegram/Telegram%20AI%20bot%20assistant_%20ready-made%20template%20for%20voice%20%26%20text%20messages.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
