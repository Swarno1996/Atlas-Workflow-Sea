# Manipulate PDF with Adobe developer API

Adobe API Wrapper See Adobe documentation: - https://developer.adobe.com/document-services/docs/overview/pdf-services-api/howtos/ - https://developer.adobe.com/document-services/docs/overview/pdf-extract-api/gettingstarted/ In short, this w

**Function:** Operations, HR and finance / documents  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** Dropbox  
**AI:** none  
**Credentials to create:** dropboxOAuth2Api, httpCustomAuth, httpHeaderAuth  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When clicking ‘Test workflow’"]):::trig
    n1["Create Asset"]:::act
    n2(["Execute Workflow Trigger"]):::trig
    n3["Adobe API Query"]:::act
    n4["Load a test pdf file"]:::act
    n5["Query + File"]:::act
    n6["Query + File + Asset information"]:::act
    n7["Process Query"]:::act
    n8["Wait 5 second"]:::act
    n9["Try to download the result"]:::act
    n10{"Switch"}:::dec
    n11["Forward response to origin workflow"]:::act
    n12["Authenticartion (get token)"]:::act
    n13["Upload PDF File (asset)"]:::act
    n10 -->|in progress| n8
    n10 -->|failed| n11
    n10 -->|other| n11
    n1 --> n6
    n5 --> n12
    n5 --> n6
    n7 --> n8
    n8 --> n9
    n3 --> n5
    n4 --> n5
    n13 --> n7
    n2 --> n12
    n2 --> n6
    n9 --> n10
    n12 --> n1
    n6 --> n13
    n0 --> n4
    n0 --> n3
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

- E-04 'Create Asset' carries a credential id from another instance; reselect it after import
- E-05 'Create Asset' has neither retry nor an error path
- E-05 'Create Asset' has no timeout
- E-04 'Load a test pdf file' carries a credential id from another instance; reselect it after import
- E-04 'Process Query' carries a credential id from another instance; reselect it after import
- E-05 'Process Query' has neither retry nor an error path
- E-05 'Process Query' has no timeout
- E-04 'Try to download the result' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/PDF_and_Document_Processing/Manipulate%20PDF%20with%20Adobe%20developer%20API.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
