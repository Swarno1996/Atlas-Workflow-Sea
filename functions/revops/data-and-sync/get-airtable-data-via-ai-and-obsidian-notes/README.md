# Get Airtable data via AI and Obsidian Notes

This workflow retrieves data from Airtable using an AI agent and integrates it with Obsidian Notes, allowing for seamless data access and organization within Obsidian.

**Function:** Revenue operations and data / data and sync  
**Tool:** n8n  
**Trigger:** webhook  
**Apps:** Airtable  
**AI:** AI nodes, OpenAI  
**Credentials to create:** airtableTokenApi, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0["Airtable"]:::act
    n1>"OpenAI Chat Model"]:::ai
    n2>"AI Agent"]:::ai
    n3["Respond to Obsidian"]:::act
    n4(["Webhook Set Up in Obsidian"]):::trig
    n2 --> n3
    n0 -.-> n2
    n1 -.-> n2
    n4 --> n2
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

- E-04 'Airtable' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat Model' carries a credential id from another instance; reselect it after import
- E-06 webhook 'Webhook Set Up in Obsidian' has no authentication; add header auth or verify a signature in code

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Airtable/Get%20Airtable%20data%20via%20AI%20and%20Obsidian%20Notes.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
