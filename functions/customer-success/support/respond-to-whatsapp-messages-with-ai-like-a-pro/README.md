# Respond to WhatsApp Messages with AI Like a Pro!

Respond to WhatsApp Messages with AI Like a Pro!. See the sticky notes in the workflow for setup.

**Function:** Customer success and support / support  
**Tool:** n8n  
**Trigger:** whatsAppTrigger  
**Apps:** WhatsApp  
**AI:** AI nodes, Google Gemini  
**Credentials to create:** googlePalmApi, whatsAppApi, whatsAppTriggerApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["WhatsApp Trigger"]):::trig
    n1["Get Audio URL"]:::act
    n2["Get Video URL"]:::act
    n3["Get Image URL"]:::act
    n4["Download Video"]:::act
    n5["Download Audio"]:::act
    n6["Download Image"]:::act
    n7>"Window Buffer Memory"]:::ai
    n8["Get User's Message"]:::act
    n9["Split Out Message Parts"]:::act
    n10>"Wikipedia"]:::ai
    n11{"Redirect Message Types"}:::dec
    n12["Get Text"]:::act
    n13["Respond to User"]:::act
    n14>"Image Explainer"]:::ai
    n15["Format Response"]:::act
    n16>"Google Gemini Chat Model"]:::ai
    n17["Google Gemini Audio"]:::act
    n18["Google Gemini Video"]:::act
    n19>"Google Gemini Chat Model1"]:::ai
    n20>"Google Gemini Chat Model2"]:::ai
    n21["Format Response1"]:::act
    n22>"Text Summarizer"]:::ai
    n23>"AI Agent"]:::ai
    n23 --> n13
    n12 --> n22
    n10 -.-> n23
    n1 --> n5
    n3 --> n6
    n2 --> n4
    n5 --> n17
    n6 --> n14
    n4 --> n18
    n15 --> n8
    n14 --> n8
    n22 --> n8
    n21 --> n8
    n0 --> n9
    n8 --> n23
    n17 --> n21
    n18 --> n15
    n7 -.-> n23
    n11 -->|Audio Message| n1
    n11 -->|Video Message| n2
    n11 -->|Image Message| n3
    n11 -->|other| n12
    n9 --> n11
    n16 -.-> n23
    n19 -.-> n14
    n20 -.-> n22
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

- E-04 'WhatsApp Trigger' carries a credential id from another instance; reselect it after import
- E-04 'Get Audio URL' carries a credential id from another instance; reselect it after import
- E-04 'Get Video URL' carries a credential id from another instance; reselect it after import
- E-04 'Get Image URL' carries a credential id from another instance; reselect it after import
- E-04 'Download Video' carries a credential id from another instance; reselect it after import
- E-05 'Download Video' has neither retry nor an error path
- E-05 'Download Video' has no timeout
- E-04 'Download Audio' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/WhatsApp/Respond%20to%20WhatsApp%20Messages%20with%20AI%20Like%20a%20Pro%21.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
