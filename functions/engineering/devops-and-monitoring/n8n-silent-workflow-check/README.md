# n8n Silent Workflow Check

Finds workflows that are active but have not run — the failure that produces no failed execution, so an error workflow never fires for it. Compares every active workflow against its last execution on a schedule and returns the ones quiet longer than your threshold. No external API key beyond an n8n API key.

**Function:** Engineering, IT and security / devops and monitoring  
**Tool:** n8n  
**Trigger:** scheduleTrigger  
**Apps:** core nodes only  
**AI:** none  
**Credentials to create:** httpHeaderAuth  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Every morning"]):::trig
    n1["Configuration"]:::act
    n2["Get workflows"]:::act
    n3["Get executions"]:::act
    n4[["Find silent workflows"]]:::code
    n0 --> n1
    n1 --> n2
    n2 --> n3
    n3 --> n4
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

- E-05 'Get workflows' has neither retry nor an error path
- E-05 'Get workflows' has no timeout
- E-05 'Get executions' has neither retry nor an error path
- E-05 'Get executions' has no timeout

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/devops/n8n%20Silent%20Workflow%20Check.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
