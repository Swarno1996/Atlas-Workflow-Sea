# AI Data Extraction with Dynamic Prompts and Baserow

AI-driven data extraction with Baserow integration.

**Function:** Operations, HR and finance / documents  
**Tool:** n8n  
**Trigger:** webhook  
**Apps:** core nodes only  
**AI:** AI nodes, OpenAI  
**Credentials to create:** httpHeaderAuth, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Baserow Event"]):::trig
    n1{"Event Type"}:::dec
    n2["Table Fields API"]:::act
    n3[["Get Prompt Fields"]]:::code
    n4["Get Event Body"]:::act
    n5["List Table API"]:::act
    n6[["Get Valid Rows"]]:::code
    n7["Get File Data"]:::act
    n8["Extract from File"]:::act
    n9["Update Row"]:::act
    n10["Get Result"]:::act
    n11["Loop Over Items"]:::act
    n12["Row Reference"]:::act
    n13>"Generate Field Value"]:::ai
    n14["Get Row"]:::act
    n15["Rows to List"]:::act
    n16[["Fields to Update"]]:::code
    n17["Loop Over Items1"]:::act
    n18["Row Ref"]:::act
    n19["Get File Data1"]:::act
    n20["Extract from File1"]:::act
    n21["Update Row1"]:::act
    n22["Get Result1"]:::act
    n23>"Generate Field Value1"]:::ai
    n24["Filter Valid Rows"]:::act
    n25["Filter Valid Fields"]:::act
    n26["Event Ref"]:::act
    n27["Event Ref1"]:::act
    n28>"OpenAI Chat Model"]:::ai
    n29>"OpenAI Chat Model1"]:::ai
    n14 --> n17
    n18 --> n19
    n26 --> n25
    n27 --> n15
    n1 -->|rows.updated| n27
    n1 -->|field.created| n26
    n1 -->|field.updated| n26
    n10 --> n9
    n9 --> n11
    n22 --> n21
    n21 --> n17
    n15 --> n24
    n0 --> n2
    n7 --> n8
    n12 --> n7
    n4 --> n1
    n19 --> n20
    n6 --> n11
    n5 --> n6
    n11 --> n12
    n16 --> n23
    n17 --> n18
    n2 --> n3
    n8 --> n13
    n24 --> n14
    n3 --> n4
    n28 -.-> n23
    n20 --> n16
    n29 -.-> n13
    n25 --> n5
    n13 --> n10
    n23 --> n22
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

- E-06 webhook 'Baserow Event' has no authentication; add header auth or verify a signature in code
- E-04 'Table Fields API' carries a credential id from another instance; reselect it after import
- E-05 'Table Fields API' has neither retry nor an error path
- E-05 'Table Fields API' has no timeout
- E-04 'List Table API' carries a credential id from another instance; reselect it after import
- E-05 'List Table API' has neither retry nor an error path
- E-05 'List Table API' has no timeout
- E-05 'Get File Data' has neither retry nor an error path

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/AI%20Data%20Extraction%20with%20Dynamic%20Prompts%20and%20Baserow.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
