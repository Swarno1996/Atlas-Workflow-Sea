# Obsidian Notes Read Aloud

Converts Obsidian notes into audio format as a podcast feed.

**Function:** Personal productivity / messaging and notes  
**Tool:** n8n  
**Trigger:** webhook  
**Apps:** Google Sheets  
**AI:** AI nodes  
**Credentials to create:** googleSheetsOAuth2Api, httpCustomAuth, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0>"OpenAI1"]:::ai
    n1(["Webhook GET Note"]):::trig
    n2(["Webhook GET Podcast Feed"]):::trig
    n3["Upload Audio to Cloudinary"]:::act
    n4>"OpenAI"]:::ai
    n5["Merge"]:::act
    n6["Aggregate"]:::act
    n7["Give Audio Unique Name"]:::act
    n8["Send Audio to Obsidian"]:::act
    n9["Rename Fields"]:::act
    n10["Append Item to Google Sheet"]:::act
    n11["Get Items from Google Sheets"]:::act
    n12[["Write RSS Feed"]]:::code
    n13["Return Podcast Feed to Webhook"]:::act
    n14["Manually Enter Other Data for Podcast Feed"]:::act
    n5 --> n6
    n4 --> n5
    n0 --> n7
    n6 --> n9
    n9 --> n10
    n12 --> n13
    n1 --> n0
    n1 --> n4
    n7 --> n3
    n7 --> n8
    n2 --> n11
    n3 --> n5
    n11 --> n14
    n14 --> n12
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

- E-04 'OpenAI1' carries a credential id from another instance; reselect it after import
- E-06 webhook 'Webhook GET Note' has no authentication; add header auth or verify a signature in code
- E-06 webhook 'Webhook GET Podcast Feed' has no authentication; add header auth or verify a signature in code
- E-04 'Upload Audio to Cloudinary' carries a credential id from another instance; reselect it after import
- E-05 'Upload Audio to Cloudinary' has neither retry nor an error path
- E-05 'Upload Audio to Cloudinary' has no timeout
- E-04 'OpenAI' carries a credential id from another instance; reselect it after import
- E-04 'Append Item to Google Sheet' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Other_Integrations_and_Use_Cases/Obsidian%20Notes%20Read%20Aloud%20using%20AI_%20Available%20as%20a%20Podcast%20Feed.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
