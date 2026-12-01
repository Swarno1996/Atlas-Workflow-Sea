# AI-Powered Children's English Storytelling on Telegram with OpenAI

Creates and tells children's stories in English using OpenAI to engage young audiences in an interactive way.

**Function:** Personal productivity / personal and fun  
**Tool:** n8n  
**Trigger:** scheduleTrigger  
**Apps:** Telegram  
**AI:** AI nodes, OpenAI  
**Credentials to create:** openAiApi, telegramApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0>"OpenAI Chat Model"]:::ai
    n1(["Schedule Trigger"]):::trig
    n2>"OpenAI Chat Model2"]:::ai
    n3>"Create a Prompt for DALL-E"]:::ai
    n4>"Recursive Character Text Splitter"]:::ai
    n5>"Create a story"]:::ai
    n6>"Generate Audio for the story"]:::ai
    n7>"Generate a Picture for the story"]:::ai
    n8["Send Story Text"]:::act
    n9["Send Audio for the story"]:::act
    n10["Send Story Picture"]:::act
    n11["Config"]:::act
    n11 --> n5
    n5 --> n6
    n5 --> n3
    n5 --> n8
    n1 --> n11
    n0 -.-> n5
    n2 -.-> n3
    n3 --> n7
    n6 --> n9
    n7 --> n10
    n4 -.-> n5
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
- E-04 'OpenAI Chat Model2' carries a credential id from another instance; reselect it after import
- E-04 'Generate Audio for the story' carries a credential id from another instance; reselect it after import
- E-04 'Generate a Picture for the story' carries a credential id from another instance; reselect it after import
- E-04 'Send Story Text' carries a credential id from another instance; reselect it after import
- E-04 'Send Audio for the story' carries a credential id from another instance; reselect it after import
- E-04 'Send Story Picture' carries a credential id from another instance; reselect it after import
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Telegram/AI-Powered%20Children_s%20English%20Storytelling%20on%20Telegram%20with%20OpenAI.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
