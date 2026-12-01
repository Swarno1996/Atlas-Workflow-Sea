# Calendar_scheduling

Check if incoming email is about appointment We use LLM to check subject and body of the email and determine if it's an appointment request.

**Function:** Personal productivity / email and calendar  
**Tool:** n8n  
**Trigger:** gmailTrigger  
**Apps:** Gmail, Google Calendar  
**AI:** AI nodes, OpenAI  
**Credentials to create:** gmailOAuth2, googleCalendarOAuth2Api, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Gmail Trigger"]):::trig
    n1>"Chat OpenAI"]:::ai
    n2>"Workflow Tool"]:::ai
    n3>"Chat OpenAI1"]:::ai
    n4["Google Calendar"]:::act
    n5(["Execute Workflow Trigger"]):::trig
    n6["Format response"]:::act
    n7["Stringify Response"]:::act
    n8["Extract start, end and name"]:::act
    n9["Filter only confirmed and with set time"]:::act
    n10{"Is appointment request"}:::dec
    n11>"Classify appointment"]:::ai
    n12>"Structured Output Parser"]:::ai
    n13["Sort"]:::act
    n14["Mark as read"]:::act
    n15["Send Reply"]:::act
    n16>"Agent"]:::ai
    n13 --> n6
    n16 --> n15
    n16 --> n14
    n1 -.-> n11
    n3 -.-> n16
    n0 --> n11
    n2 -.-> n16
    n6 --> n7
    n4 --> n9
    n11 --> n10
    n10 -->|yes| n16
    n5 --> n4
    n12 -.-> n11
    n8 --> n13
    n9 --> n8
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

- E-04 'Gmail Trigger' carries a credential id from another instance; reselect it after import
- E-04 'Chat OpenAI' carries a credential id from another instance; reselect it after import
- E-04 'Chat OpenAI1' carries a credential id from another instance; reselect it after import
- E-04 'Google Calendar' carries a credential id from another instance; reselect it after import
- E-04 'Mark as read' carries a credential id from another instance; reselect it after import
- E-04 'Send Reply' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/Suggest%20meeting%20slots%20using%20AI.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
