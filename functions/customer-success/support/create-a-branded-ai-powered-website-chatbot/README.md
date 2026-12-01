# Create a Branded AI-Powered Website Chatbot

Ensure these referance this workflow, replace placeholders modify business hours modify timezones Custom Branded n8n Chatbot Built by Wayne Simpson at nocodecreative.io ☕ If you find this useful, feel free to buy me a coffee Watch the Setup

**Function:** Customer success and support / support  
**Tool:** n8n  
**Trigger:** executeWorkflowTrigger  
**Apps:** MicrosoftOutlook  
**AI:** AI nodes, OpenAI  
**Credentials to create:** microsoftOutlookOAuth2Api, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0>"Window Buffer Memory"]:::ai
    n1["Respond to Webhook"]:::act
    n2>"OpenAI Chat Model"]:::ai
    n3>"Make Appointment"]:::ai
    n4(["Execute Workflow Trigger"]):::trig
    n5["varResponse"]:::act
    n6[["freeTimeSlots"]]:::code
    n7["Get Events"]:::act
    n8>"Get Availability"]:::ai
    n9>"Send Message"]:::ai
    n10(["Chat Trigger"]):::trig
    n11{"Switch"}:::dec
    n12["varMessageResponse"]:::act
    n13["Send Message1"]:::act
    n14>"AI Agent"]:::ai
    n15{"If"}:::dec
    n16["Respond With Initial Message"]:::act
    n15 -->|yes| n14
    n15 -->|no| n16
    n11 -->|availability| n7
    n11 -->|message| n13
    n14 --> n1
    n7 --> n6
    n10 --> n15
    n9 -.-> n14
    n13 --> n12
    n6 --> n5
    n8 -.-> n14
    n3 -.-> n14
    n2 -.-> n14
    n0 -.-> n14
    n4 --> n11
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
- E-04 'Make Appointment' carries a credential id from another instance; reselect it after import
- E-04 'Get Events' carries a credential id from another instance; reselect it after import
- E-05 'Get Events' has neither retry nor an error path
- E-05 'Get Events' has no timeout
- E-04 'Send Message1' carries a credential id from another instance; reselect it after import
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/Create%20a%20Branded%20AI-Powered%20Website%20Chatbot.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
