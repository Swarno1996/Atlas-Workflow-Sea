# AI-Powered Children's Arabic Storytelling on Telegram

A Telegram bot that uses OpenAI to generate and narrate children's stories in Arabic, making storytelling interactive and educational for young users.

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
    n1>"OpenAI Chat Model1"]:::ai
    n2(["Schedule Trigger"]):::trig
    n3>"Recursive Character Text Splitter"]:::ai
    n4>"OpenAI Chat Model2"]:::ai
    n5>"Create a Prompt for DALL-E"]:::ai
    n6>"Generate an Image for the Story"]:::ai
    n7>"Generate Audio for the Story"]:::ai
    n8["Send the Story To Channel"]:::act
    n9["Send Image to the Channel"]:::act
    n10>"Translate the Story to Arabic"]:::ai
    n11["Send Audio to the Channel"]:::act
    n12>"Create a Story for Kids"]:::ai
    n2 --> n12
    n0 -.-> n12
    n1 -.-> n10
    n4 -.-> n5
    n12 --> n10
    n12 --> n5
    n5 --> n6
    n7 --> n11
    n10 --> n8
    n10 --> n7
    n6 --> n9
    n3 -.-> n12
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
- E-04 'OpenAI Chat Model1' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat Model2' carries a credential id from another instance; reselect it after import
- E-04 'Generate an Image for the Story' carries a credential id from another instance; reselect it after import
- E-04 'Generate Audio for the Story' carries a credential id from another instance; reselect it after import
- E-04 'Send the Story To Channel' carries a credential id from another instance; reselect it after import
- E-04 'Send Image to the Channel' carries a credential id from another instance; reselect it after import
- E-04 'Send Audio to the Channel' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Telegram/AI-Powered%20Children_s%20Arabic%20Storytelling%20on%20Telegram.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
