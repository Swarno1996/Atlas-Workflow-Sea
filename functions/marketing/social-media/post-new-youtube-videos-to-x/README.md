# Post New YouTube Videos to X

Automatically posts new YouTube videos to X (formerly Twitter).

**Function:** Marketing / social media  
**Tool:** n8n  
**Trigger:** scheduleTrigger  
**Apps:** Twitter, YouTube  
**AI:** AI nodes  
**Credentials to create:** openAiApi, twitterOAuth2Api, youTubeOAuth2Api  
**Checked:** lint and import

```mermaid
flowchart LR
    n0["Post to X"]:::act
    n1>"Generate Post for X with ChatGPT"]:::ai
    n2["Fetch Latest Videos"]:::act
    n3(["Check Every 30 Min"]):::trig
    n3 --> n2
    n2 --> n1
    n1 --> n0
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

- E-04 'Post to X' carries a credential id from another instance; reselect it after import
- E-04 'Generate Post for X with ChatGPT' carries a credential id from another instance; reselect it after import
- E-04 'Fetch Latest Videos' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Instagram_Twitter_Social_Media/Post%20New%20YouTube%20Videos%20to%20X.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
