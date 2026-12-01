# Publish one video natively to TikTok Instagram and YouTube with PostWire

Takes one idea and one video URL, writes a native caption per network (length, hashtags and format per platform) and publishes to every connected account in a single call.

**Function:** Marketing / social media  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** core nodes only  
**AI:** none  
**Credentials to create:** httpHeaderAuth  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When you click Test workflow"]):::trig
    n1["Your idea, video and platforms"]:::act
    n2["Write a native caption per platform"]:::act
    n3["Publish to every connected account"]:::act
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

- E-05 'Write a native caption per platform' has neither retry nor an error path
- E-05 'Write a native caption per platform' has no timeout
- E-05 'Publish to every connected account' has neither retry nor an error path
- E-05 'Publish to every connected account' has no timeout

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Instagram_Twitter_Social_Media/Publish%20one%20video%20natively%20to%20TikTok%20Instagram%20and%20YouTube%20with%20PostWire.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
