# Detect Empty Workflow Outputs with an Optional Keptick Receipt

Check distinct completed-record IDs, including empty and malformed output. Runs locally without an account; sending a count-only Keptick receipt is optional.

**Function:** Engineering, IT and security / devops and monitoring  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** core nodes only  
**AI:** none  
**Credentials to create:** none  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Run the demo"]):::trig
    n1["Configure check"]:::act
    n2[["Fictional completed outputs"]]:::code
    n3[["Check completed outputs"]]:::code
    n4{"Send receipt enabled?"}:::dec
    n5["Inspect local result"]:::act
    n6["Send count-only receipt"]:::act
    n7[["Verify receipt accepted"]]:::code
    n0 --> n1
    n1 --> n2
    n2 --> n3
    n3 --> n4
    n4 -->|yes| n6
    n4 -->|no| n5
    n6 --> n7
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

- E-05 'Send count-only receipt' has neither retry nor an error path

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/devops/Detect%20Empty%20Workflow%20Outputs%20with%20an%20Optional%20Keptick%20Receipt.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
