# Text automations using Apple Shortcuts

Implements text-based automations with Apple Shortcuts.

**Function:** Personal productivity / messaging and notes  
**Tool:** n8n  
**Trigger:** webhook  
**Apps:** core nodes only  
**AI:** AI nodes  
**Credentials to create:** openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0{"Switch"}:::dec
    n1["Respond to Shortcut"]:::act
    n2(["Webhook from Shortcut"]):::trig
    n3>"OpenAI - Make Shorter"]:::ai
    n4>"OpenAI - Make Longer"]:::ai
    n5>"OpenAI - Correct Grammar"]:::ai
    n6>"OpenAI - To Spanish"]:::ai
    n7>"OpenAI - To English"]:::ai
    n0 -->|spanish| n6
    n0 -->|english| n7
    n0 -->|grammar| n5
    n0 -->|shorter| n3
    n0 -->|longer| n4
    n7 --> n1
    n6 --> n1
    n4 --> n1
    n3 --> n1
    n2 --> n0
    n5 --> n1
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

- E-06 webhook 'Webhook from Shortcut' has no authentication; add header auth or verify a signature in code
- E-04 'OpenAI - Make Shorter' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI - Make Longer' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI - Correct Grammar' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI - To Spanish' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI - To English' carries a credential id from another instance; reselect it after import
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Other_Integrations_and_Use_Cases/Text%20automations%20using%20Apple%20Shortcuts.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
