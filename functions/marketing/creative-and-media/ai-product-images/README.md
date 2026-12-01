# AI product Images

AI product Images. See the sticky notes in the workflow for setup.

**Function:** Marketing / creative and media  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** Google Drive  
**AI:** AI nodes, OpenAI  
**Credentials to create:** googleDriveOAuth2Api, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When clicking ‘Test workflow’"]):::trig
    n1["Google Drive"]:::act
    n2["Google Drive1"]:::act
    n3>"OpenAI"]:::ai
    n4["Google Drive2"]:::act
    n5["Google Drive3"]:::act
    n6>"OpenAI1"]:::ai
    n7>"OpenAI Chat Model"]:::ai
    n8>"AI prompt agent"]:::ai
    n9>"Structured Output Parser"]:::ai
    n10["Split Out"]:::act
    n11["HTTP Request1"]:::act
    n12["Loop Over Items1"]:::act
    n13["Wait"]:::act
    n14["Convert to File"]:::act
    n15>"OpenAI2"]:::ai
    n16["Google Drive4"]:::act
    n0 --> n1
    n1 --> n2
    n2 --> n3
    n4 --> n5
    n5 --> n6
    n3 --> n4
    n6 --> n15
    n7 -.-> n8
    n8 --> n10
    n9 -.-> n8
    n10 --> n12
    n11 --> n14
    n12 --> n13
    n13 --> n11
    n14 --> n16
    n15 --> n8
    n16 --> n12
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

- E-04 'Google Drive' carries a credential id from another instance; reselect it after import
- E-04 'Google Drive1' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI' carries a credential id from another instance; reselect it after import
- E-04 'Google Drive2' carries a credential id from another instance; reselect it after import
- E-04 'Google Drive3' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI1' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat Model' carries a credential id from another instance; reselect it after import
- E-05 'HTTP Request1' has neither retry nor an error path

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/AI%20product%20imagines.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
