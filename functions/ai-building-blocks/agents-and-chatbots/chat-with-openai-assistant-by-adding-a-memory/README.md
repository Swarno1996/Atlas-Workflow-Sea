# Chat with OpenAI Assistant (by adding a memory)

Read contents of the chat from memory Call the assistant, passing in the previous chat messages Add the latest chat messages to the memory Return the model output Try me out 1.

**Function:** AI building blocks / agents and chatbots  
**Tool:** n8n  
**Trigger:** chatTrigger  
**Apps:** core nodes only  
**AI:** AI nodes  
**Credentials to create:** openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0>"OpenAI Assistant"]:::ai
    n1>"Calculator"]:::ai
    n2>"Chat Memory Manager"]:::ai
    n3>"Chat Memory Manager1"]:::ai
    n4["Aggregate"]:::act
    n5["Edit Fields"]:::act
    n6["Limit"]:::act
    n7(["Chat Trigger"]):::trig
    n8>"Window Buffer Memory"]:::ai
    n6 --> n5
    n4 --> n0
    n1 -.-> n0
    n7 --> n2
    n0 --> n3
    n2 --> n4
    n3 --> n6
    n8 -.-> n7
    n8 -.-> n2
    n8 -.-> n3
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

- E-04 'OpenAI Assistant' carries a credential id from another instance; reselect it after import
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/Chat%20with%20OpenAI%20Assistant%20%28by%20adding%20a%20memory%29.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
