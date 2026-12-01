# Automate Your RFP Process with OpenAI Assistants

Automate Your RFP Process with OpenAI Assistants. See the sticky notes in the workflow for setup.

**Function:** Sales / proposals and rfps  
**Tool:** n8n  
**Trigger:** webhook  
**Apps:** Gmail, GoogleDocs, Slack  
**AI:** AI nodes, OpenAI  
**Credentials to create:** gmailOAuth2, googleDocsOAuth2Api, openAiApi, slackApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0["Get RFP Data"]:::act
    n1>"Item List Output Parser"]:::ai
    n2["For Each Question..."]:::act
    n3["Set Variables"]:::act
    n4["Create new RFP Response Document"]:::act
    n5>"OpenAI Chat Model"]:::ai
    n6["Send Chat Notification"]:::act
    n7["Send Email Notification"]:::act
    n8["Add Metadata to Response Doc"]:::act
    n9["Record Question & Answer in Response Doc"]:::act
    n10>"Answer Question with Context"]:::ai
    n11(["Wait for Request"]):::trig
    n12>"Extract Questions From RFP"]:::ai
    n0 --> n3
    n3 --> n4
    n11 --> n0
    n5 -.-> n12
    n2 --> n7
    n2 --> n10
    n1 -.-> n12
    n7 --> n6
    n12 --> n2
    n8 --> n12
    n10 --> n9
    n4 --> n8
    n9 --> n2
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

- E-04 'Create new RFP Response Document' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat Model' carries a credential id from another instance; reselect it after import
- E-04 'Send Chat Notification' carries a credential id from another instance; reselect it after import
- E-04 'Send Email Notification' carries a credential id from another instance; reselect it after import
- E-04 'Add Metadata to Response Doc' carries a credential id from another instance; reselect it after import
- E-04 'Record Question & Answer in Response Doc' carries a credential id from another instance; reselect it after import
- E-04 'Answer Question with Context' carries a credential id from another instance; reselect it after import
- E-06 webhook 'Wait for Request' has no authentication; add header auth or verify a signature in code

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/Automate%20Your%20RFP%20Process%20with%20OpenAI%20Assistants.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
