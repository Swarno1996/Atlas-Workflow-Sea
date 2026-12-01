# Auto-label incoming Gmail messages with AI nodes

Automatically labels incoming Gmail messages using AI. The workflow retrieves message content, suggests labels like Partnership or Inquiry, and assigns them for better organization.

**Function:** Personal productivity / email and calendar  
**Tool:** n8n  
**Trigger:** gmailTrigger  
**Apps:** Gmail  
**AI:** AI nodes, OpenAI  
**Credentials to create:** gmailOAuth2, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Gmail trigger"]):::trig
    n1["Get message content"]:::act
    n2["Set label values"]:::act
    n3["Get all labels"]:::act
    n4["Split out assigned labels"]:::act
    n5["Merge corresponding labels"]:::act
    n6["Aggregate label IDs"]:::act
    n7["Add labels to message"]:::act
    n8>"Assign labels for message"]:::ai
    n9>"JSON Parser"]:::ai
    n10>"OpenAI Chat"]:::ai
    n9 -.-> n8
    n10 -.-> n8
    n0 --> n1
    n3 --> n5
    n2 --> n3
    n2 --> n4
    n6 --> n7
    n1 --> n8
    n8 --> n2
    n4 --> n5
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

- E-04 'Gmail trigger' carries a credential id from another instance; reselect it after import
- E-04 'Get message content' carries a credential id from another instance; reselect it after import
- E-04 'Get all labels' carries a credential id from another instance; reselect it after import
- E-04 'Add labels to message' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Gmail_and_Email_Automation/Auto-label%20incoming%20Gmail%20messages%20with%20AI%20nodes.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
