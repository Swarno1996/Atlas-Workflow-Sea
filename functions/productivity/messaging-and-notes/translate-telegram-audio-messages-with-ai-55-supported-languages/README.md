# Translate Telegram audio messages with AI (55 supported languages)

Receives voice messages, transcribes them, and sends back translations in over 50 languages.

**Function:** Personal productivity / messaging and notes  
**Tool:** n8n  
**Trigger:** telegramTrigger  
**Apps:** Telegram  
**AI:** AI nodes, OpenAI  
**Credentials to create:** openAiApi, telegramApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Telegram Trigger"]):::trig
    n1["Text reply"]:::act
    n2["Telegram1"]:::act
    n3>"OpenAI Chat Model"]:::ai
    n4["Input Error Handling"]:::act
    n5["Settings"]:::act
    n6>"Auto-detect and translate"]:::ai
    n7["Audio reply"]:::act
    n8>"OpenAI2"]:::ai
    n9>"OpenAI"]:::ai
    n9 --> n7
    n8 --> n6
    n5 --> n4
    n2 --> n8
    n0 --> n5
    n3 -.-> n6
    n4 --> n2
    n6 --> n1
    n6 --> n9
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

- E-04 'Telegram Trigger' carries a credential id from another instance; reselect it after import
- E-04 'Text reply' carries a credential id from another instance; reselect it after import
- E-04 'Telegram1' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat Model' carries a credential id from another instance; reselect it after import
- E-04 'Audio reply' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI2' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Telegram/Translate%20Telegram%20audio%20messages%20with%20AI%20%2855%20supported%20languages%29.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
