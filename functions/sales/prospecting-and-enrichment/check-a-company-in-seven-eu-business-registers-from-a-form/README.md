# Check a company in seven EU business registers from a form

Somebody submits a company name or registration number through an n8n Form and the workflow reads the official business register of Czechia, Estonia, Finland, France, Norway, Poland or Slovakia, then branches on whether the company is still active.

**Function:** Sales / prospecting and enrichment  
**Tool:** n8n  
**Trigger:** formTrigger  
**Apps:** Apify  
**AI:** none  
**Credentials to create:** none  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Someone submits the form"]):::trig
    n1["Look up the official register"]:::act
    n2{"Is the company still active"}:::dec
    n3["Passed, keep the register fields"]:::act
    n4["Not active, send it to a human"]:::act
    n0 --> n1
    n1 --> n2
    n2 -->|yes| n3
    n2 -->|no| n4
    classDef trig fill:#efe5cf,stroke:#2a2018,color:#2a2018
    classDef dec fill:#fff8e8,stroke:#9a2a1c,color:#2a2018
    classDef code fill:#e6efe9,stroke:#2f5d50,color:#1d332c
    classDef store fill:#e9e4f2,stroke:#4b3d78,color:#2a2240
    classDef sub fill:#e3edf5,stroke:#2b4f6e,color:#1c3247
    classDef ai fill:#f6e7e1,stroke:#9a2a1c,color:#3d1a12
    classDef act fill:#ffffff,stroke:#6b5f50,color:#2a2018
```

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Forms_and_Surveys/Check%20a%20company%20in%20seven%20EU%20business%20registers%20from%20a%20form.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
