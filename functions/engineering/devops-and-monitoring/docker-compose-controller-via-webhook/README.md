# Docker Compose Controller via Webhook

Start or stop Docker Compose services on your server via authenticated HTTP POST request with n8n + SSH.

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
    n1["Start"]:::act
    n2["Stop"]:::act
    n3["Respond - Started"]:::act
    n4["Respond - Started Already"]:::act
    n5["Respond - Stopped"]:::act
    n6["Respond - Already Stopped"]:::act
    n7{"Started?"}:::dec
    n8{"Stopped?"}:::dec
    n9["Stop and Error"]:::act
    n10{"Action??"}:::dec
    n11{"Exist Route?"}:::dec
    n0 --> n11
    n1 --> n7
    n2 --> n8
    n7 -->|yes| n3
    n7 -->|no| n4
    n8 -->|yes| n5
    n8 -->|no| n6
    n10 -->|yes| n1
    n10 -->|no| n2
    n11 -->|yes| n10
    n11 -->|no| n9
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
- E-04 'Start' carries a credential id from another instance; reselect it after import
- E-04 'Stop' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/devops/docker-compose-controller.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
