# Conversational Interviews with AI Agents and n8n Forms

Implements AI-powered conversational interviews using n8n Forms for interactive data collection.

**Function:** Research and intelligence / web research  
**Tool:** n8n  
**Trigger:** formTrigger  
**Apps:** Google Sheets, Redis  
**AI:** AI nodes, LmChatGroq  
**Credentials to create:** googleSheetsOAuth2Api, groqApi, redis  
**Checked:** lint and import

```mermaid
flowchart LR
    n0{"Stop Interview?"}:::dec
    n1["Generate Row"]:::act
    n2["Generate Row1"]:::act
    n3>"Clear For Next Interview"]:::ai
    n4["Send Reply To Agent"]:::act
    n5(["Start Interview"]):::trig
    n6["Get Answer"]:::act
    n7["Set Interview Topic"]:::act
    n8["UUID"]:::act
    n9["Generate Row2"]:::act
    n10["Create Session"]:::act
    n11["Update Session"]:::act
    n12["Update Session1"]:::act
    n13["Update Session2"]:::act
    n14{"Valid Session?"}:::dec
    n15["Respond to Webhook"]:::act
    n16>"Window Buffer Memory2"]:::ai
    n17>"Window Buffer Memory"]:::ai
    n18["Redirect to Completion Screen"]:::act
    n19(["Webhook"]):::trig
    n20["404 Not Found"]:::act
    n21>"AI Researcher"]:::ai
    n22["Parse Response"]:::act
    n23>"Groq Chat Model"]:::ai
    n24["Show Transcript"]:::act
    n25["Save to Google Sheet"]:::act
    n26["Session to List"]:::act
    n27["Messages To JSON"]:::act
    n28["Query By Session"]:::act
    n29["Get Session"]:::act
    n8 --> n10
    n19 --> n28
    n6 --> n1
    n29 --> n26
    n1 --> n12
    n20 --> n15
    n21 --> n22
    n2 --> n13
    n9 --> n11
    n10 --> n9
    n22 --> n0
    n11 --> n7
    n14 -->|yes| n24
    n14 -->|no| n20
    n23 -.-> n21
    n26 --> n27
    n24 --> n15
    n5 --> n8
    n0 -->|yes| n2
    n0 -->|no| n6
    n12 --> n4
    n13 --> n3
    n27 --> n25
    n28 --> n14
    n4 --> n21
    n7 --> n21
    n17 -.-> n3
    n16 -.-> n21
    n3 --> n18
    n18 --> n29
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

- E-04 'Create Session' carries a credential id from another instance; reselect it after import
- E-04 'Update Session' carries a credential id from another instance; reselect it after import
- E-04 'Update Session1' carries a credential id from another instance; reselect it after import
- E-04 'Update Session2' carries a credential id from another instance; reselect it after import
- E-06 webhook 'Webhook' has no authentication; add header auth or verify a signature in code
- E-04 'Groq Chat Model' carries a credential id from another instance; reselect it after import
- E-04 'Save to Google Sheet' carries a credential id from another instance; reselect it after import
- E-04 'Query By Session' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Forms_and_Surveys/Conversational%20Interviews%20with%20AI%20Agents%20and%20n8n%20Forms.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
