# Telegram Bot with Supabase memory and OpenAI assistant integration

Adds long-term memory with Supabase to a Telegram bot, coupled with OpenAI for rich, context-aware conversations.

**Function:** AI building blocks / agents and chatbots  
**Tool:** n8n  
**Trigger:** telegramTrigger  
**Apps:** Supabase, Telegram  
**AI:** none  
**Credentials to create:** openAiApi, supabaseApi, telegramApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Get New Message"]):::trig
    n1["OPENAI - Create thread"]:::act
    n2["Create User"]:::act
    n3["Merge"]:::act
    n4["OPENAI - Send message"]:::act
    n5["OPENAI - Run assistant"]:::act
    n6["OPENAI - Get messages"]:::act
    n7["Send Message to User"]:::act
    n8{"If User exists"}:::dec
    n9["Find User"]:::act
    n3 --> n4
    n9 --> n8
    n2 --> n3
    n8 -->|yes| n3
    n8 -->|no| n1
    n0 --> n9
    n6 --> n7
    n4 --> n5
    n1 --> n2
    n5 --> n6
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

- E-04 'Get New Message' carries a credential id from another instance; reselect it after import
- E-04 'OPENAI - Create thread' carries a credential id from another instance; reselect it after import
- E-05 'OPENAI - Create thread' has neither retry nor an error path
- E-05 'OPENAI - Create thread' has no timeout
- E-04 'Create User' carries a credential id from another instance; reselect it after import
- E-04 'OPENAI - Send message' carries a credential id from another instance; reselect it after import
- E-05 'OPENAI - Send message' has neither retry nor an error path
- E-05 'OPENAI - Send message' has no timeout

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Telegram/Telegram%20Bot%20with%20Supabase%20memory%20and%20OpenAI%20assistant%20integration.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
