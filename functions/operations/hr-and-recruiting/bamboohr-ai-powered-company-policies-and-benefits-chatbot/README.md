# BambooHR AI-Powered Company Policies and Benefits Chatbot

BambooHR AI-Powered Company Policies and Benefits Chatbot. See the sticky notes in the workflow for setup.

**Function:** Operations, HR and finance / hr and recruiting  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** BambooHr  
**AI:** AI nodes, OpenAI  
**Credentials to create:** bambooHrApi, openAiApi, supabaseApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When clicking ‘Test workflow’"]):::trig
    n1>"Default Data Loader"]:::ai
    n2>"Embeddings OpenAI"]:::ai
    n3>"Recursive Character Text Splitter"]:::ai
    n4>"Window Buffer Memory"]:::ai
    n5>"OpenAI Chat Model"]:::ai
    n6>"Vector Store Tool"]:::ai
    n7>"OpenAI Chat Model1"]:::ai
    n8>"Embeddings OpenAI1"]:::ai
    n9>"Employee Lookup Tool"]:::ai
    n10>"OpenAI Chat Model2"]:::ai
    n11>"OpenAI Chat Model3"]:::ai
    n12>"OpenAI Chat Model4"]:::ai
    n13>"Auto-fixing Output Parser"]:::ai
    n14>"OpenAI Chat Model5"]:::ai
    n15>"Structured Output Parser"]:::ai
    n16["GET all files"]:::act
    n17["Filter out files from undesired categories"]:::act
    n18["Split out individual files"]:::act
    n19["Filter out non-pdf files"]:::act
    n20["Download file from BambooHR"]:::act
    n21>"Supabase Vector Store"]:::ai
    n22(["Employee initiates a conversation"]):::trig
    n23>"Supabase Vector Store Retrieval"]:::ai
    n24(["AI-Powered HR Benefits and Company Policies Chatbot"]):::trig
    n25>"Text Classifier"]:::ai
    n26["GET all employees"]:::act
    n27["Filter out other employees"]:::act
    n28["Stringify employee record for response"]:::act
    n29["GET all employees (second path)"]:::act
    n30["Extract departments"]:::act
    n31["Ensure uniqueness in department list"]:::act
    n32>"Extract department"]:::ai
    n33["Retrieve all employees"]:::act
    n34["Filter out other departments"]:::act
    n35["Extract relevant employee fields"]:::act
    n36>"Identify most senior employee"]:::ai
    n37["Format name for response"]:::act
    n38>"HR AI Agent"]:::ai
    n16 --> n17
    n25 --> n26
    n25 --> n29
    n2 -.-> n21
    n26 --> n27
    n5 -.-> n38
    n6 -.-> n38
    n8 -.-> n23
    n32 --> n33
    n7 -.-> n6
    n10 -.-> n25
    n11 -.-> n32
    n12 -.-> n36
    n14 -.-> n13
    n1 -.-> n21
    n30 --> n31
    n9 -.-> n38
    n4 -.-> n38
    n33 --> n34
    n19 --> n20
    n15 -.-> n13
    n13 -.-> n36
    n27 --> n28
    n18 --> n19
    n20 --> n21
    n34 --> n35
    n36 --> n37
    n29 --> n30
    n23 -.-> n6
    n35 --> n36
    n22 --> n38
    n3 -.-> n1
    n0 --> n16
    n31 --> n32
    n17 --> n18
    n24 --> n25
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

- E-04 'Embeddings OpenAI' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat Model' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat Model1' carries a credential id from another instance; reselect it after import
- E-04 'Embeddings OpenAI1' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat Model2' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat Model3' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat Model4' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat Model5' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/HR_and_Recruitment/BambooHR%20AI-Powered%20Company%20Policies%20and%20Benefits%20Chatbot.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
