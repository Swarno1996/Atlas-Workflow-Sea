# Speed Up Social Media Banners With BannerBear.com

Automates the creation of social media banners using BannerBear.com.

**Function:** Marketing / creative and media  
**Tool:** n8n  
**Trigger:** formTrigger  
**Apps:** Bannerbear, Discord  
**AI:** AI nodes  
**Credentials to create:** bannerbearApi, discordBotApi, httpQueryAuth, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["n8n Form Trigger"]):::trig
    n1["Upload to Cloudinary"]:::act
    n2["Send to Bannerbear Template"]:::act
    n3["Set Parameters"]:::act
    n4["Download Banner"]:::act
    n5["Discord"]:::act
    n6>"Generate AI Banner Image"]:::ai
    n3 --> n6
    n4 --> n5
    n0 --> n3
    n1 --> n2
    n6 --> n1
    n2 --> n4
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

- E-04 'Upload to Cloudinary' carries a credential id from another instance; reselect it after import
- E-05 'Upload to Cloudinary' has neither retry nor an error path
- E-05 'Upload to Cloudinary' has no timeout
- E-04 'Send to Bannerbear Template' carries a credential id from another instance; reselect it after import
- E-05 'Download Banner' has neither retry nor an error path
- E-05 'Download Banner' has no timeout
- E-04 'Discord' carries a credential id from another instance; reselect it after import
- E-04 'Generate AI Banner Image' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Instagram_Twitter_Social_Media/Speed%20Up%20Social%20Media%20Banners%20With%20BannerBear.com.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
