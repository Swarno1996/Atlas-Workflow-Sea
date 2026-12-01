# Share YouTube Videos with AI Summaries on Discord

This workflow automatically shares new YouTube videos on Discord along with AI-generated summaries of their content, leveraging caption data.

**Function:** Marketing / social media  
**Tool:** n8n  
**Trigger:** rssFeedReadTrigger  
**Apps:** Discord, RssFeedRead  
**AI:** AI nodes  
**Credentials to create:** discordWebhookApi, openAiApi, youTubeOAuth2Api  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["YouTube Video Trigger"]):::trig
    n1["Retrieve Caption Data"]:::act
    n2["Download Captions"]:::act
    n3["Caption File Conversion"]:::act
    n4>"Caption Summary with ChatGPT"]:::ai
    n5["Post to Discord"]:::act
    n6["Find English Captions"]:::act
    n2 --> n3
    n6 --> n2
    n1 --> n6
    n0 --> n1
    n3 --> n4
    n4 --> n5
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

- E-04 'Retrieve Caption Data' carries a credential id from another instance; reselect it after import
- E-05 'Retrieve Caption Data' has neither retry nor an error path
- E-05 'Retrieve Caption Data' has no timeout
- E-04 'Download Captions' carries a credential id from another instance; reselect it after import
- E-05 'Download Captions' has neither retry nor an error path
- E-05 'Download Captions' has no timeout
- E-04 'Caption Summary with ChatGPT' carries a credential id from another instance; reselect it after import
- E-04 'Post to Discord' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Discord/Share%20YouTube%20Videos%20with%20AI%20Summaries%20on%20Discord.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
