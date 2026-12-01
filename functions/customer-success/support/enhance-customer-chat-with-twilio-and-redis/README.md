# Enhance Customer Chat with Twilio and Redis

Implements message buffering for customer chats using Twilio and Redis.

**Function:** Customer success and support / support  
**Tool:** n8n  
**Trigger:** twilioTrigger  
**Apps:** Redis, Twilio  
**AI:** AI nodes, OpenAI  
**Credentials to create:** openAiApi, redis, twilioApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0>"OpenAI Chat Model"]:::ai
    n1["No Operation, do nothing"]:::act
    n2["Add to Messages Stack"]:::act
    n3{"Should Continue?"}:::dec
    n4>"Window Buffer Memory"]:::ai
    n5(["Twilio Trigger"]):::trig
    n6["Get Latest Message Stack"]:::act
    n7["Send Reply"]:::act
    n8["Wait 5 seconds"]:::act
    n9>"Get Chat History"]:::ai
    n10>"Window Buffer Memory1"]:::ai
    n11["Get Messages Buffer"]:::act
    n12>"AI Agent"]:::ai
    n12 --> n7
    n5 --> n2
    n5 --> n8
    n8 --> n6
    n9 --> n11
    n3 -->|yes| n9
    n3 -->|no| n1
    n0 -.-> n12
    n11 --> n12
    n4 -.-> n12
    n10 -.-> n9
    n6 --> n3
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
- E-04 'Add to Messages Stack' carries a credential id from another instance; reselect it after import
- E-04 'Twilio Trigger' carries a credential id from another instance; reselect it after import
- E-04 'Get Latest Message Stack' carries a credential id from another instance; reselect it after import
- E-04 'Send Reply' carries a credential id from another instance; reselect it after import
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Other_Integrations_and_Use_Cases/Enhance%20Customer%20Chat%20by%20Buffering%20Messages%20with%20Twilio%20and%20Redis.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
