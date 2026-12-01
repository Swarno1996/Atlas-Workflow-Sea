# Gmail AI auto-responder: create draft replies to incoming emails

When I receive an Email ... that Needs a Reply Generate a Reply ...as a Draft in the conversation

**Function:** Personal productivity / email and calendar  
**Tool:** n8n  
**Trigger:** gmailTrigger  
**Apps:** Gmail  
**AI:** AI nodes, OpenAI  
**Credentials to create:** gmailOAuth2, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Gmail Trigger"]):::trig
    n1{"If Needs Reply"}:::dec
    n2>"JSON Parser"]:::ai
    n3>"OpenAI Chat"]:::ai
    n4>"OpenAI Chat Model"]:::ai
    n5["Gmail - Create Draft"]:::act
    n6>"Assess if message needs a reply"]:::ai
    n7>"Generate email reply"]:::ai
    n2 -.-> n6
    n3 -.-> n6
    n0 --> n6
    n1 -->|yes| n7
    n4 -.-> n7
    n7 --> n5
    n6 --> n1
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
- E-04 'OpenAI Chat' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat Model' carries a credential id from another instance; reselect it after import
- E-04 'Gmail - Create Draft' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Gmail_and_Email_Automation/Gmail%20AI%20Auto-Responder_%20Create%20Draft%20Replies%20to%20incoming%20emails.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
