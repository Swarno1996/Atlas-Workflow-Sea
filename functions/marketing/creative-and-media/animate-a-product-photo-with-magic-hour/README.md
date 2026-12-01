# Animate a product photo with Magic Hour

Animate a product photo into a short video, require completion, and download MP4 binary data. Requires the Magic Hour community node and API credits.

**Function:** Marketing / creative and media  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** MagicHour  
**AI:** none  
**Credentials to create:** magicHourApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Run manually"]):::trig
    n1["Magic Hour"]:::act
    n2{"Require complete"}:::dec
    n3["Download result"]:::act
    n4["Stop incomplete job"]:::act
    n0 --> n1
    n1 --> n2
    n2 -->|yes| n3
    n2 -->|no| n4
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

- E-04 'Magic Hour' carries a credential id from another instance; reselect it after import
- E-05 'Download result' has neither retry nor an error path
- E-05 'Download result' has no timeout

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Other_Integrations_and_Use_Cases/Animate%20a%20product%20photo%20with%20Magic%20Hour.json (also published as 2 near copies)

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
