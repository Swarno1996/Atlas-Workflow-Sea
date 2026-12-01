# Monitor X Search with Xquik

Searches X with Xquik, normalizes matching posts, and builds an email-ready social listening digest.

**Function:** Marketing / social media  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** core nodes only  
**AI:** none  
**Credentials to create:** none  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Manual Trigger"]):::trig
    n1["Search Settings"]:::act
    n2["Search X with Xquik"]:::act
    n3[["Build Digest"]]:::code
    n0 --> n1
    n1 --> n2
    n2 --> n3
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

- E-05 'Search X with Xquik' has neither retry nor an error path

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Instagram_Twitter_Social_Media/Monitor%20X%20Search%20with%20Xquik.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
