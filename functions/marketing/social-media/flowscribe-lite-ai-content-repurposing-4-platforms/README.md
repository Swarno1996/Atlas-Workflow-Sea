# FlowScribe Lite - AI Content Repurposing (4 Platforms)

Converts one blog post into four optimized social media posts for Twitter, LinkedIn, Instagram, and Facebook using OpenAI.

**Function:** Marketing / social media  
**Tool:** n8n  
**Trigger:** webhook  
**Apps:** Google Sheets, OpenAI  
**AI:** none  
**Credentials to create:** googleSheetsOAuth2Api  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Receive Content"]):::trig
    n1[["Validate Input"]]:::code
    n2["AI: Quick Analysis"]:::act
    n3[["Merge Data"]]:::code
    n4["Generate: Twitter Thread"]:::act
    n5["Generate: LinkedIn Post"]:::act
    n6["Generate: Instagram Caption"]:::act
    n7["Generate: Facebook Post"]:::act
    n8[["Collect Results"]]:::code
    n9["Save to Google Sheets"]:::act
    n10["Respond: Success"]:::act
    n0 --> n1
    n1 --> n2
    n2 --> n3
    n3 --> n4
    n3 --> n5
    n3 --> n6
    n3 --> n7
    n4 --> n8
    n5 --> n8
    n6 --> n8
    n7 --> n8
    n8 --> n9
    n8 --> n10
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

- E-06 webhook 'Receive Content' has no authentication; add header auth or verify a signature in code

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Instagram_Twitter_Social_Media/FlowScribe%20Lite%20-%20AI%20Content%20Repurposing%204%20Platforms.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
