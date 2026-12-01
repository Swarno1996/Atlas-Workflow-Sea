# Resilient REST API Sync with Retries, Validation, and Sanitized Errors

Demonstrates a credential-free REST API sync with bounded retries, record normalization, schema validation, and sanitized failure output.

**Function:** Engineering, IT and security / integration patterns  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** core nodes only  
**AI:** none  
**Credentials to create:** none  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Run Demo"]):::trig
    n1["Set Demo Configuration"]:::act
    n2["Fetch API Records"]:::act
    n3[["Normalize and Validate Records"]]:::code
    n4["Validated Records"]:::act
    n5[["Sanitize Failure"]]:::code
    n6["Failure Record"]:::act
    n0 --> n1
    n1 --> n2
    n2 --> n3
    n2 --> n5
    n3 --> n4
    n3 --> n5
    n5 --> n6
    classDef trig fill:#efe5cf,stroke:#2a2018,color:#2a2018
    classDef dec fill:#fff8e8,stroke:#9a2a1c,color:#2a2018
    classDef code fill:#e6efe9,stroke:#2f5d50,color:#1d332c
    classDef store fill:#e9e4f2,stroke:#4b3d78,color:#2a2240
    classDef sub fill:#e3edf5,stroke:#2b4f6e,color:#1c3247
    classDef ai fill:#f6e7e1,stroke:#9a2a1c,color:#3d1a12
    classDef act fill:#ffffff,stroke:#6b5f50,color:#2a2018
```

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Other_Integrations_and_Use_Cases/Resilient%20REST%20API%20Sync%20with%20Retries%2C%20Validation%2C%20and%20Sanitized%20Errors.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
