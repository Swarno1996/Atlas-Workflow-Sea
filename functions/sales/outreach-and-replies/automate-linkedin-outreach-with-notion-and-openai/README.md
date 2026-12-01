# Automate LinkedIn Outreach with Notion and OpenAI

Automates LinkedIn outreach by fetching daily posts from a Notion database, formatting them with OpenAI for LinkedIn engagement, and then posting them to LinkedIn.

**Function:** Sales / outreach and replies  
**Tool:** n8n  
**Trigger:** scheduleTrigger  
**Apps:** LinkedIn, Notion  
**AI:** AI nodes  
**Credentials to create:** linkedInOAuth2Api, notionApi, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Schedule Trigger"]):::trig
    n1["Set post status to Done"]:::act
    n2["Post on LinkedIn"]:::act
    n3["Combine text+image"]:::act
    n4["Fetch image from post"]:::act
    n5>"Reformat Post Text"]:::ai
    n6["get all content from post page"]:::act
    n7["Pull together all text blocks + image"]:::act
    n8["query entries from Notion table for today"]:::act
    n2 --> n1
    n0 --> n8
    n3 --> n2
    n5 --> n3
    n4 --> n3
    n6 --> n7
    n7 --> n4
    n7 --> n5
    n8 --> n6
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

- E-04 'Set post status to "Done"' carries a credential id from another instance; reselect it after import
- E-04 'Post on LinkedIn' carries a credential id from another instance; reselect it after import
- E-05 'Fetch image from post' has neither retry nor an error path
- E-05 'Fetch image from post' has no timeout
- E-04 'Reformat Post Text' carries a credential id from another instance; reselect it after import
- E-04 'get all content from post page' carries a credential id from another instance; reselect it after import
- E-04 'query entries from Notion table for today' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Notion/Automate%20LinkedIn%20Outreach%20with%20Notion%20and%20OpenAI.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
