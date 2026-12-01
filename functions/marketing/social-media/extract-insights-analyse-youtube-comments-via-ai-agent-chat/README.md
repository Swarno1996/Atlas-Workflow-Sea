# Extract insights & analyse YouTube comments via AI Agent chat

... or watch set up video 13 min !Youtube Thumbnail !5min Logo AI Agent To Chat With Youtube Made by Mark Shcherbakov from community 5minAI Navigating the content generation and optimization process can be complex, especially without significant audience insight.

**Function:** Marketing / social media  
**Tool:** n8n  
**Trigger:** chatTrigger  
**Apps:** core nodes only  
**AI:** AI nodes, OpenAI  
**Credentials to create:** httpQueryAuth, openAiApi, postgres  
**Checked:** lint and import

```mermaid
flowchart LR
    n0>"OpenAI Chat Model"]:::ai
    n1>"get_channel_details"]:::ai
    n2>"get_video_description"]:::ai
    n3>"get_list_of_videos"]:::ai
    n4>"get_list_of_comments"]:::ai
    n5>"search"]:::ai
    n6>"analyze_thumbnail"]:::ai
    n7>"video_transcription"]:::ai
    n8>"Postgres Chat Memory"]:::ai
    n9>"AI Agent"]:::ai
    n10(["When chat message received"]):::trig
    n11["Get Comments"]:::act
    n12(["Execute Workflow Trigger"]):::trig
    n13["Get Channel Details"]:::act
    n14["Get Video Description"]:::act
    n15["Edit Fields"]:::act
    n16["Run Query"]:::act
    n17["Get Videos by Channel"]:::act
    n18["Response"]:::act
    n19{"Switch"}:::dec
    n20["Get Video Transcription"]:::act
    n21>"OpenAI"]:::ai
    n21 --> n18
    n19 -->|get_channel_details| n13
    n19 -->|video_details| n14
    n19 -->|comments| n11
    n19 -->|search| n16
    n19 -->|videos| n17
    n19 -->|analyze_thumbnail| n21
    n19 -->|video_transcription| n20
    n5 -.-> n9
    n16 --> n18
    n15 --> n18
    n11 --> n15
    n0 -.-> n9
    n6 -.-> n9
    n3 -.-> n9
    n13 --> n18
    n1 -.-> n9
    n7 -.-> n9
    n8 -.-> n9
    n4 -.-> n9
    n14 --> n18
    n17 --> n18
    n2 -.-> n9
    n20 --> n18
    n12 --> n19
    n10 --> n9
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

- E-04 'OpenAI Chat Model' carries a credential id from another instance; reselect it after import
- E-04 'Postgres Chat Memory' carries a credential id from another instance; reselect it after import
- E-04 'Get Comments' carries a credential id from another instance; reselect it after import
- E-05 'Get Comments' has neither retry nor an error path
- E-05 'Get Comments' has no timeout
- E-04 'Get Channel Details' carries a credential id from another instance; reselect it after import
- E-05 'Get Channel Details' has neither retry nor an error path
- E-05 'Get Channel Details' has no timeout

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/AI_Research_RAG_and_Data_Analysis/Extract%20insights%20%26%20analyse%20YouTube%20comments%20via%20AI%20Agent%20chat.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
