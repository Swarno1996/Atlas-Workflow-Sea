# AI Social Media Caption Creator

Welcome to my AI Social Media Caption Creator Workflow!

**Function:** Marketing / social media  
**Tool:** n8n  
**Trigger:** airtableTrigger  
**Apps:** Airtable  
**AI:** AI nodes, OpenAI  
**Credentials to create:** airtableTokenApi, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0>"AI Agent"]:::ai
    n1>"OpenAI Chat Model"]:::ai
    n2>"Window Buffer Memory"]:::ai
    n3["Get Airtable Record Data"]:::act
    n4["Wait 1 Minute"]:::act
    n5["Format Fields"]:::act
    n6["Post Caption into Airtable Record"]:::act
    n7(["Airtable Trigger: New Record"]):::trig
    n8["Background Info"]:::act
    n0 --> n5
    n5 --> n6
    n4 --> n3
    n8 -.-> n0
    n1 -.-> n0
    n2 -.-> n0
    n3 --> n0
    n7 --> n4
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
- E-04 'Get Airtable Record Data' carries a credential id from another instance; reselect it after import
- E-04 'Post Caption into Airtable Record' carries a credential id from another instance; reselect it after import
- E-04 'Airtable Trigger: New Record' carries a credential id from another instance; reselect it after import
- E-04 'Background Info' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/AI%20Social%20Media%20Caption%20Creator%20creates%20social%20media%20post%20captions%20in%20Airtable.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
