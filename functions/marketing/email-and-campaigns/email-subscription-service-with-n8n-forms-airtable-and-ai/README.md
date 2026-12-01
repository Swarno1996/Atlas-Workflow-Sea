# Email Subscription Service with n8n Forms, Airtable and AI

Manages email subscriptions with n8n Forms, stores data in Airtable, and uses AI for processing.

**Function:** Marketing / email and campaigns  
**Tool:** n8n  
**Trigger:** scheduleTrigger  
**Apps:** Airtable, Gmail  
**AI:** AI nodes, LmChatGroq  
**Credentials to create:** airtableTokenApi, gmailOAuth2, groqApi, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Schedule Trigger"]):::trig
    n1["Search daily"]:::act
    n2["Search weekly"]:::act
    n3["confirmation email1"]:::act
    n4[/"Execute Workflow"/]:::sub
    n5["Create Event"]:::act
    n6(["Execute Workflow Trigger"]):::trig
    n7(["Unsubscribe Form"]):::trig
    n8["Set Email Vars"]:::act
    n9["Log Last Sent"]:::act
    n10["Search surprise"]:::act
    n11["Should Send = True"]:::act
    n12[["Should Send?"]]:::code
    n13["Create Subscriber"]:::act
    n14["Update Subscriber"]:::act
    n15(["Subscribe Form"]):::trig
    n16["Execution Data"]:::act
    n17>"Window Buffer Memory"]:::ai
    n18>"Wikipedia"]:::ai
    n19>"Content Generation Agent"]:::ai
    n20>"Groq Chat Model"]:::ai
    n21>"Generate Image"]:::ai
    n22["Resize Image"]:::act
    n23["Send Message"]:::act
    n18 -.-> n19
    n5 --> n4
    n22 --> n8
    n1 --> n5
    n23 --> n9
    n12 --> n11
    n2 --> n5
    n16 --> n19
    n21 --> n22
    n8 --> n23
    n15 --> n13
    n20 -.-> n19
    n10 --> n12
    n0 --> n10
    n0 --> n1
    n0 --> n2
    n7 --> n14
    n13 --> n3
    n11 --> n5
    n17 -.-> n19
    n19 --> n21
    n6 --> n16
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

- E-04 'Search daily' carries a credential id from another instance; reselect it after import
- E-04 'Search weekly' carries a credential id from another instance; reselect it after import
- E-04 'confirmation email1' carries a credential id from another instance; reselect it after import
- E-04 'Log Last Sent' carries a credential id from another instance; reselect it after import
- E-04 'Search surprise' carries a credential id from another instance; reselect it after import
- E-04 'Create Subscriber' carries a credential id from another instance; reselect it after import
- E-04 'Update Subscriber' carries a credential id from another instance; reselect it after import
- E-04 'Groq Chat Model' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Forms_and_Surveys/Email%20Subscription%20Service%20with%20n8n%20Forms%2C%20Airtable%20and%20AI.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
