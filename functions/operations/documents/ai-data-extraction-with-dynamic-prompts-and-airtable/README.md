# AI Data Extraction with Dynamic Prompts and Airtable

AI-driven data extraction with Airtable integration.

**Function:** Operations, HR and finance / documents  
**Tool:** n8n  
**Trigger:** webhook  
**Apps:** Airtable  
**AI:** AI nodes, OpenAI  
**Credentials to create:** airtableTokenApi, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0{"Event Type"}:::dec
    n1[["Get Prompt Fields"]]:::code
    n2["Get File Data"]:::act
    n3["Extract from File"]:::act
    n4["Get Result"]:::act
    n5["Loop Over Items"]:::act
    n6["Row Reference"]:::act
    n7>"Generate Field Value"]:::ai
    n8[["Fields to Update"]]:::code
    n9["Loop Over Items1"]:::act
    n10["Row Ref"]:::act
    n11["Get File Data1"]:::act
    n12["Extract from File1"]:::act
    n13["Get Result1"]:::act
    n14>"Generate Field Value1"]:::ai
    n15["Filter Valid Rows"]:::act
    n16["Filter Valid Fields"]:::act
    n17["Event Ref"]:::act
    n18["Event Ref1"]:::act
    n19>"OpenAI Chat Model"]:::ai
    n20>"OpenAI Chat Model1"]:::ai
    n21["Get Webhook Payload"]:::act
    n22[["Parse Event"]]:::code
    n23["Get Table Schema"]:::act
    n24["Fetch Records"]:::act
    n25["Update Row"]:::act
    n26["Get Row"]:::act
    n27["Add Row ID to Payload"]:::act
    n28["Update Record"]:::act
    n29(["Airtable Webhook"]):::trig
    n30(["When clicking ‘Test workflow’"]):::trig
    n31["Set Airtable Vars"]:::act
    n32["Get Table Schema1"]:::act
    n33["Get Input Field"]:::act
    n34["RecordsChanged Webhook"]:::act
    n35["FieldsChanged Webhook"]:::act
    n26 --> n15
    n10 --> n11
    n17 --> n16
    n18 --> n26
    n0 -->|row.updated| n18
    n0 -->|field.created| n17
    n0 -->|field.updated| n17
    n4 --> n25
    n25 --> n5
    n13 --> n27
    n22 --> n0
    n24 --> n5
    n2 --> n3
    n6 --> n2
    n28 --> n9
    n11 --> n12
    n5 --> n6
    n29 --> n23
    n8 --> n14
    n23 --> n1
    n9 --> n10
    n3 --> n7
    n15 --> n9
    n33 --> n34
    n1 --> n21
    n32 --> n33
    n19 -.-> n14
    n31 --> n32
    n31 --> n35
    n12 --> n8
    n20 -.-> n7
    n16 --> n24
    n21 --> n22
    n7 --> n4
    n27 --> n28
    n14 --> n13
    n30 --> n31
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

- E-05 'Get File Data' has neither retry nor an error path
- E-05 'Get File Data' has no timeout
- E-05 'Get File Data1' has neither retry nor an error path
- E-05 'Get File Data1' has no timeout
- E-04 'OpenAI Chat Model' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat Model1' carries a credential id from another instance; reselect it after import
- E-04 'Get Webhook Payload' carries a credential id from another instance; reselect it after import
- E-05 'Get Webhook Payload' has neither retry nor an error path

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/AI%20Data%20Extraction%20with%20Dynamic%20Prompts%20and%20Airtable.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
