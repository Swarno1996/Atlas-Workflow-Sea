# Content to 9:16 Aspect Image Generator v1

AlexK1919 !Alex Kim I’m Alex, an AI-Native Workflow Automation Architect Building Solutions to Optimize your Personal and Professional Life.

**Function:** Marketing / creative and media  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** Airtable  
**AI:** AI nodes  
**Credentials to create:** airtableTokenApi, httpCustomAuth, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When clicking ‘Test workflow’"]):::trig
    n1["Set Guidelines"]:::act
    n2["Get Brand Guidelines"]:::act
    n3["Get SEO Keywords"]:::act
    n4["Remove Duplicates"]:::act
    n5["Keyword Filter"]:::act
    n6["Get Content"]:::act
    n7["Split Out Content"]:::act
    n8["Split Out Keywords"]:::act
    n9["Limit"]:::act
    n10>"Script Prep"]:::ai
    n11["Split Out Scenes"]:::act
    n12["Split Out TN Prompt"]:::act
    n13["Leo - Improve Prompt1"]:::act
    n14["Leo - Get imageId1"]:::act
    n15["Prompt Settings"]:::act
    n16["Leo - Generate Image1"]:::act
    n17["Wait 30 Seconds"]:::act
    n18["Leo - Improve Prompt"]:::act
    n19["Leo - Get imageId"]:::act
    n20["Prompt Settings1"]:::act
    n21["Leo - Generate Image"]:::act
    n22["Wait 30 Seconds1"]:::act
    n23["Loop Over Items"]:::act
    n24["Add Asset Info"]:::act
    n25["Add Asset Info1"]:::act
    n26>"Wikipedia"]:::ai
    n9 --> n10
    n26 -.-> n10
    n6 --> n7
    n10 --> n12
    n10 --> n11
    n5 --> n4
    n1 --> n3
    n25 --> n23
    n23 --> n20
    n15 --> n13
    n17 --> n14
    n3 --> n5
    n20 --> n18
    n11 --> n23
    n22 --> n19
    n19 --> n25
    n4 --> n8
    n7 --> n9
    n14 --> n24
    n8 --> n6
    n12 --> n15
    n2 --> n1
    n21 --> n22
    n18 --> n21
    n16 --> n17
    n13 --> n16
    n0 --> n2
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

- E-04 'Get Brand Guidelines' carries a credential id from another instance; reselect it after import
- E-04 'Get SEO Keywords' carries a credential id from another instance; reselect it after import
- E-04 'Get Content' carries a credential id from another instance; reselect it after import
- E-04 'Script Prep' carries a credential id from another instance; reselect it after import
- E-04 'Leo - Improve Prompt1' carries a credential id from another instance; reselect it after import
- E-05 'Leo - Improve Prompt1' has neither retry nor an error path
- E-05 'Leo - Improve Prompt1' has no timeout
- E-04 'Leo - Get imageId1' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/Generate%209_16%20Images%20from%20Content%20and%20Brand%20Guidelines.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
