# Daily Podcast Summary

Daily Podcast Summary This workflow will summarize the content in the day's top podcasts for a certain genre, then send you the podcasts with summaries by email Setup: 1.

**Function:** Personal productivity / messaging and notes  
**Tool:** n8n  
**Trigger:** scheduleTrigger  
**Apps:** Gmail, OpenAI  
**AI:** none  
**Credentials to create:** gmailOAuth2, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0["Gmail"]:::act
    n1["TaddyTopDaily"]:::act
    n2["Genre"]:::act
    n3["Split Out"]:::act
    n4["Whisper Transcribe Audio"]:::act
    n5["Final Data"]:::act
    n6[["Merge Results"]]:::code
    n7["HTML"]:::act
    n8["Summarize Podcast"]:::act
    n9(["Schedule"]):::trig
    n10["Request Audio Crop"]:::act
    n11["Get Download Link"]:::act
    n12["Download Cut MP3"]:::act
    n13["Download Podcast"]:::act
    n14["Wait"]:::act
    n15{"If Downloads Ready"}:::dec
    n7 --> n0
    n14 --> n11
    n2 --> n1
    n9 --> n2
    n3 --> n13
    n5 --> n6
    n6 --> n7
    n1 --> n3
    n12 --> n4
    n13 --> n10
    n11 --> n15
    n8 --> n5
    n15 -->|yes| n12
    n15 -->|no| n14
    n10 --> n11
    n4 --> n8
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

- E-04 'Gmail' carries a credential id from another instance; reselect it after import
- E-05 'TaddyTopDaily' has neither retry nor an error path
- E-05 'TaddyTopDaily' has no timeout
- E-04 'Whisper Transcribe Audio' carries a credential id from another instance; reselect it after import
- E-05 'Whisper Transcribe Audio' has neither retry nor an error path
- E-05 'Whisper Transcribe Audio' has no timeout
- E-04 'Summarize Podcast' carries a credential id from another instance; reselect it after import
- E-05 'Request Audio Crop' has neither retry nor an error path

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/Daily%20Podcast%20Summary.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
