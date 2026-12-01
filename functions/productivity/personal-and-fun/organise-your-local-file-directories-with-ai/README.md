# Organise Your Local File Directories With AI

Organise Your Local File Directories With AI. See the sticky notes in the workflow for setup.

**Function:** Personal productivity / personal and fun  
**Tool:** n8n  
**Trigger:** localFileTrigger  
**Apps:** ExecuteCommand, LocalFile  
**AI:** AI nodes, LmChatMistralCloud  
**Credentials to create:** mistralCloudApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Local File Trigger"]):::trig
    n1["Get Files and Folders"]:::act
    n2["Files and Folders to Array"]:::act
    n3>"Mistral Cloud Chat Model"]:::ai
    n4>"Structured Output Parser"]:::ai
    n5["Set Variables"]:::act
    n6["Move Files into Folders"]:::act
    n7{"If Has Target Files..."}:::dec
    n8["Get Suggestions to List"]:::act
    n9>"AI File Manager"]:::ai
    n5 --> n1
    n9 --> n8
    n0 --> n5
    n1 --> n2
    n7 -->|yes| n9
    n8 --> n6
    n3 -.-> n9
    n4 -.-> n9
    n2 --> n7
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

- E-04 'Mistral Cloud Chat Model' carries a credential id from another instance; reselect it after import
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/Organise%20Your%20Local%20File%20Directories%20With%20AI.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
