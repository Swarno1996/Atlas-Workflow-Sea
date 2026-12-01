# Contact Form Text Classifier for eCommerce

Contact Form Text Classifier for eCommerce. See the sticky notes in the workflow for setup.

**Function:** Customer success and support / support  
**Tool:** n8n  
**Trigger:** formTrigger  
**Apps:** EmailSend, Google Sheets  
**AI:** AI nodes, OpenAI  
**Credentials to create:** googleSheetsOAuth2Api, openAiApi, smtp  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["On form submission"]):::trig
    n1>"Text Classifier"]:::ai
    n2>"OpenAI"]:::ai
    n3["Prod. Dep."]:::act
    n4["Quote Dep."]:::act
    n5["Gen. Dep."]:::act
    n6["Order Dep."]:::act
    n7["Other Dep."]:::act
    n8["Quote DB"]:::act
    n9["Prod DB"]:::act
    n10["General DB"]:::act
    n11["Order DB"]:::act
    n12["Other DB"]:::act
    n2 -.-> n1
    n5 --> n10
    n6 --> n11
    n7 --> n12
    n3 --> n9
    n4 --> n8
    n1 --> n4
    n1 --> n3
    n1 --> n5
    n1 --> n6
    n1 --> n7
    n0 --> n1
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

- E-04 'OpenAI' carries a credential id from another instance; reselect it after import
- E-04 'Prod. Dep.' carries a credential id from another instance; reselect it after import
- E-04 'Quote Dep.' carries a credential id from another instance; reselect it after import
- E-04 'Gen. Dep.' carries a credential id from another instance; reselect it after import
- E-04 'Order Dep.' carries a credential id from another instance; reselect it after import
- E-04 'Other Dep.' carries a credential id from another instance; reselect it after import
- E-04 'Quote DB' carries a credential id from another instance; reselect it after import
- E-04 'Prod DB' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Gmail_and_Email_Automation/Modular%20%26%20Customizable%20AI-Powered%20Email%20Routing_%20Text%20Classifier%20for%20eCommerce.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
