# Linux System Update via Webhook

Linux System Update via Webhook. See the sticky notes in the workflow for setup.

**Function:** Engineering, IT and security / devops and monitoring  
**Tool:** n8n  
**Trigger:** webhook  
**Apps:** Ssh  
**AI:** none  
**Credentials to create:** httpBasicAuth, sshPassword  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Webhook"]):::trig
    n1["Execute a command"]:::act
    n2["Respond to Webhook"]:::act
    n0 --> n1
    n1 --> n2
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

- E-04 'Webhook' carries a credential id from another instance; reselect it after import
- E-04 'Execute a command' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/devops/linux-update-via-webhook.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
