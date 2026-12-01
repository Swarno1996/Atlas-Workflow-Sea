# API Schema Extractor

Extracts API schemas from web services for documentation or integration purposes.

**Function:** Engineering, IT and security / integration patterns  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** Google Drive, Google Sheets  
**AI:** AI nodes, Google Gemini  
**Credentials to create:** googleSheetsOAuth2Api, httpHeaderAuth, httpQueryAuth  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When clicking ‘Test workflow’"]):::trig
    n1["Web Search For API Schema"]:::act
    n2["Scrape Webpage Contents"]:::act
    n3["Results to List"]:::act
    n4>"Recursive Character Text Splitter1"]:::ai
    n5["Content Chunking @ 50k Chars"]:::act
    n6["Split Out Chunks"]:::act
    n7>"Default Data Loader"]:::ai
    n8["Set Embedding Variables"]:::act
    n9(["Execute Workflow Trigger"]):::trig
    n10["Execution Data"]:::act
    n11{"EventRouter"}:::dec
    n12>"Google Gemini Chat Model"]:::ai
    n13["Successful Runs"]:::act
    n14["For Each Document..."]:::act
    n15>"Embeddings Google Gemini"]:::ai
    n16>"Has API Documentation?"]:::ai
    n17>"Store Document Embeddings"]:::ai
    n18>"Embeddings Google Gemini1"]:::ai
    n19>"Google Gemini Chat Model1"]:::ai
    n20>"Extract API Operations"]:::ai
    n21>"Search in Relevant Docs"]:::ai
    n22["Wait"]:::act
    n23["Remove Dupes"]:::act
    n24["Filter Results"]:::act
    n25[/"Research"/]:::sub
    n26{"Has Results?"}:::dec
    n27["Response Empty"]:::act
    n28["Response OK"]:::act
    n29["Combine Docs"]:::act
    n30["Template to List"]:::act
    n31["Query Templates"]:::act
    n32>"Google Gemini Chat Model2"]:::ai
    n33["For Each Template..."]:::act
    n34["Query & Docs"]:::act
    n35>"Identify Service Products"]:::ai
    n36["Extract API Templates"]:::act
    n37>"Embeddings Google Gemini2"]:::ai
    n38>"Search in Relevant Docs1"]:::ai
    n39["Combine Docs1"]:::act
    n40["Query & Docs1"]:::act
    n41["For Each Template...1"]:::act
    n42[["Merge Lists"]]:::code
    n43["Remove Duplicates"]:::act
    n44["Append Row"]:::act
    n45["Response OK1"]:::act
    n46{"Has Operations?"}:::dec
    n47["Response Empty1"]:::act
    n48["Research Pending"]:::act
    n49["Research Result"]:::act
    n50["Research Error"]:::act
    n51["Extract Pending"]:::act
    n52["Research Event"]:::act
    n53["Extract Event"]:::act
    n54[/"Extract"/]:::sub
    n55["Extract Result"]:::act
    n56["Extract Error"]:::act
    n57["Get API Operations"]:::act
    n58[["Contruct JSON Schema"]]:::code
    n59["Upload to Drive"]:::act
    n60["Set Upload Fields"]:::act
    n61["Response OK2"]:::act
    n62["Generate Event"]:::act
    n63["Generate Pending"]:::act
    n64[/"Generate"/]:::sub
    n65["Generate Error"]:::act
    n66["Generate Result"]:::act
    n67["Get All Extract"]:::act
    n68["Get All Research"]:::act
    n69["For Each Research..."]:::act
    n70["For Each Extract..."]:::act
    n71["Wait1"]:::act
    n72{"All Research Done?"}:::dec
    n73{"All Extract Done?"}:::dec
    n74["Get All Generate"]:::act
    n75{"All Generate Done?"}:::dec
    n76["For Each Generate..."]:::act
    n77["Wait2"]:::act
    n78{"Has Results?1"}:::dec
    n79["Response Scrape Error"]:::act
    n80{"Has Results?3"}:::dec
    n81["Response No API Docs"]:::act
    n22 --> n69
    n71 --> n70
    n77 --> n76
    n54 --> n55
    n54 --> n56
    n64 --> n66
    n64 --> n65
    n25 --> n49
    n25 --> n50
    n44 --> n45
    n11 -->|research| n1
    n11 -->|extraction| n31
    n11 -->|generate| n57
    n42 --> n46
    n29 --> n34
    n26 -->|yes| n3
    n26 -->|no| n27
    n34 --> n33
    n23 --> n2
    n39 --> n40
    n56 --> n71
    n53 --> n54
    n78 -->|yes| n16
    n78 -->|no| n79
    n80 -->|yes| n8
    n80 -->|no| n81
    n40 --> n41
    n10 --> n11
    n55 --> n71
    n24 --> n23
    n65 --> n77
    n62 --> n64
    n50 --> n22
    n52 --> n25
    n51 --> n53
    n66 --> n77
    n67 --> n73
    n46 -->|yes| n43
    n46 -->|no| n47
    n31 --> n30
    n49 --> n22
    n3 --> n24
    n13 --> n78
    n59 --> n61
    n63 --> n62
    n74 --> n75
    n68 --> n72
    n48 --> n52
    n6 --> n17
    n30 --> n33
    n73 -->|yes| n74
    n73 -->|no| n70
    n43 --> n44
    n60 --> n59
    n75 -->|no| n76
    n72 -->|yes| n67
    n72 -->|no| n69
    n57 --> n58
    n7 -.-> n17
    n70 --> n74
    n70 --> n51
    n58 --> n60
    n14 --> n28
    n14 --> n5
    n76 --> n63
    n69 --> n67
    n69 --> n48
    n33 --> n35
    n33 --> n21
    n36 --> n41
    n41 --> n20
    n41 --> n38
    n20 --> n42
    n16 --> n80
    n2 --> n13
    n21 --> n29
    n8 --> n14
    n15 -.-> n17
    n9 --> n10
    n12 -.-> n16
    n38 --> n39
    n18 -.-> n21
    n37 -.-> n38
    n19 -.-> n20
    n32 -.-> n35
    n35 --> n36
    n17 --> n14
    n1 --> n26
    n5 --> n6
    n0 --> n68
    n4 -.-> n7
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

- E-05 'Web Search For API Schema' has no timeout
- E-05 'Scrape Webpage Contents' has neither retry nor an error path
- E-05 'Scrape Webpage Contents' has no timeout
- E-04 'Get All Research' carries a credential id from another instance; reselect it after import
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Other_Integrations_and_Use_Cases/API%20Schema%20Extractor.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
