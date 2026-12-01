# Telegram to Spotify with OpenAI

Lets users request songs or playlists in Telegram and automatically create them in Spotify via OpenAI.

**Function:** Personal productivity / personal and fun  
**Tool:** n8n  
**Trigger:** telegramTrigger  
**Apps:** Spotify, Telegram  
**AI:** AI nodes  
**Credentials to create:** openAiApi, spotifyOAuth2Api, telegramApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Telegram Trigger"]):::trig
    n1>"OpenAI - Ask about a track"]:::ai
    n2["Search track"]:::act
    n3["Add song"]:::act
    n4["Next Song"]:::act
    n5["Resume play"]:::act
    n6["Currently Playing"]:::act
    n7["Merge"]:::act
    n8{"If"}:::dec
    n9["Message parser"]:::act
    n10["Not found error message"]:::act
    n11["Return message to Telegram"]:::act
    n12["Define Now Playing"]:::act
    n8 -->|yes| n3
    n8 -->|no| n10
    n7 --> n11
    n3 --> n4
    n3 --> n9
    n4 --> n5
    n4 --> n9
    n5 --> n6
    n2 --> n8
    n2 --> n9
    n9 --> n7
    n0 --> n1
    n0 --> n7
    n6 --> n12
    n6 --> n9
    n12 --> n9
    n10 --> n9
    n1 --> n2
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
- E-04 'OpenAI - Ask about a track' carries a credential id from another instance; reselect it after import
- E-04 'Search track' carries a credential id from another instance; reselect it after import
- E-04 'Add song' carries a credential id from another instance; reselect it after import
- E-04 'Next Song' carries a credential id from another instance; reselect it after import
- E-04 'Resume play' carries a credential id from another instance; reselect it after import
- E-04 'Currently Playing' carries a credential id from another instance; reselect it after import
- E-04 'Return message to Telegram' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Telegram/Telegram%20to%20Spotify%20with%20OpenAI.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
