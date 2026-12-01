# Docsify example

Main Docsify webhook In response, n8n serves the main html page with the Docsify JS library Single page requests Docsify may request default pages (i.e.

**Function:** Engineering, IT and security / integration patterns  
**Tool:** n8n  
**Trigger:** webhook  
**Apps:** ExecuteCommand, N8n, ReadWriteFile  
**AI:** AI nodes, OpenAI  
**Credentials to create:** n8nApi, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0["CONFIG"]:::act
    n1["Convert to File"]:::act
    n2{"HasFile?"}:::dec
    n3["Extract from File"]:::act
    n4["Main Page"]:::act
    n5["Instance overview"]:::act
    n6["Sort-workflows"]:::act
    n7{"doc action"}:::dec
    n8["Empty Set"]:::act
    n9["Load Doc File"]:::act
    n10["Respond with markdown"]:::act
    n11["Respond with HTML"]:::act
    n12["Save New Doc File"]:::act
    n13["Blank Doc File"]:::act
    n14["Fetch Single Workflow1"]:::act
    n15["Fill Workflow Table"]:::act
    n16>"Basic LLM Chain"]:::ai
    n17>"OpenAI Chat Model"]:::ai
    n18>"Structured Output Parser"]:::ai
    n19>"Auto-fixing Output Parser"]:::ai
    n20["Respond with main page HTML"]:::act
    n21["Workflow Tags"]:::act
    n22["No Operation, do nothing"]:::act
    n23["Merge"]:::act
    n24["Fallback file name"]:::act
    n25["mkdir"]:::act
    n26["Merge1"]:::act
    n27["Edit Page"]:::act
    n28["Workflow md content"]:::act
    n29{"Is Action Edit?1"}:::dec
    n30{"Is Action Edit?2"}:::dec
    n31[["Generate Mermaid Chart"]]:::code
    n32["Merge2"]:::act
    n33["Generated Doc"]:::act
    n34["Passthrough"]:::act
    n35["Merge3"]:::act
    n36["Merge4"]:::act
    n37["Merge5"]:::act
    n38["Edit Fields"]:::act
    n39{"Is Action Save?"}:::dec
    n40["Merge6"]:::act
    n41["Respond OK on Save"]:::act
    n42(["single workflow"]):::trig
    n43{"file types"}:::dec
    n44["Get All Workflows"]:::act
    n45{"md files"}:::dec
    n46["Get Workflow tags"]:::act
    n47(["docsify"]):::trig
    n23 --> n29
    n25 --> n26
    n0 --> n36
    n0 --> n37
    n26 --> n2
    n32 --> n33
    n35 --> n30
    n36 --> n4
    n37 --> n43
    n40 --> n39
    n47 --> n0
    n47 --> n36
    n2 -->|yes| n3
    n2 -->|no| n14
    n45 -->|README.md| n44
    n45 -->|docs| n7
    n45 -->|summary.md| n46
    n45 -->|tags| n44
    n45 -->|other| n22
    n27 --> n11
    n8 --> n26
    n4 --> n20
    n7 -->|view| n25
    n7 -->|view| n9
    n7 -->|view| n34
    n7 -->|edit| n25
    n7 -->|edit| n9
    n7 -->|edit| n34
    n7 -->|recreate| n25
    n7 -->|recreate| n8
    n7 -->|recreate| n34
    n7 -->|save| n38
    n43 -->|.md| n45
    n38 --> n1
    n38 --> n40
    n34 --> n35
    n34 --> n23
    n33 --> n1
    n33 --> n30
    n9 --> n26
    n21 --> n10
    n13 --> n30
    n6 --> n15
    n16 --> n32
    n1 --> n12
    n39 -->|yes| n41
    n42 --> n0
    n42 --> n37
    n42 --> n0
    n42 --> n37
    n29 -->|yes| n13
    n29 -->|no| n16
    n29 -->|no| n32
    n30 -->|yes| n27
    n30 -->|no| n28
    n3 --> n35
    n44 --> n6
    n46 --> n21
    n5 --> n10
    n17 -.-> n16
    n17 -.-> n19
    n12 --> n40
    n24 --> n10
    n15 --> n5
    n28 --> n10
    n14 --> n31
    n14 --> n23
    n31 --> n23
    n22 --> n24
    n18 -.-> n19
    n19 -.-> n16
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

- E-04 'Fetch Single Workflow1' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat Model' carries a credential id from another instance; reselect it after import
- E-06 webhook 'single workflow' has no authentication; add header auth or verify a signature in code
- E-04 'Get All Workflows' carries a credential id from another instance; reselect it after import
- E-04 'Get Workflow tags' carries a credential id from another instance; reselect it after import
- E-06 webhook 'docsify' has no authentication; add header auth or verify a signature in code

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/%F0%9F%93%9A%20Auto-generate%20documentation%20for%20n8n%20workflows%20with%20GPT%20and%20Docsify.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
