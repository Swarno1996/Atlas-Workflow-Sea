# Automate Sales Meeting Prep with AI & APIFY Sent To WhatsApp

Automate Sales Meeting Prep with AI & APIFY Sent To WhatsApp. See the sticky notes in the workflow for setup.

**Function:** Sales / meetings and calls  
**Tool:** n8n  
**Trigger:** executeWorkflowTrigger  
**Apps:** Gmail, Google Calendar, WhatsApp  
**AI:** AI nodes, OpenAI  
**Credentials to create:** gmailOAuth2, googleCalendarOAuth2Api, httpQueryAuth, openAiApi, whatsAppApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0["Get Message Contents"]:::act
    n1["Simplify Emails"]:::act
    n2["Check For Upcoming Meetings"]:::act
    n3>"OpenAI Chat Model2"]:::ai
    n4>"Extract Attendee Information"]:::ai
    n5(["Execute Workflow Trigger"]):::trig
    n6>"OpenAI Chat Model"]:::ai
    n7["Get Last Correspondence"]:::act
    n8>"OpenAI Chat Model1"]:::ai
    n9>"OpenAI Chat Model3"]:::ai
    n10["WhatsApp Business Cloud"]:::act
    n11(["Schedule Trigger"]):::trig
    n12["Return LinkedIn Success"]:::act
    n13["Return LinkedIn Error"]:::act
    n14["Return Email Error"]:::act
    n15["Return Email Success"]:::act
    n16["Set Route Email"]:::act
    n17["Set Route Linkedin"]:::act
    n18{"Router"}:::dec
    n19["Return LinkedIn Error1"]:::act
    n20{"Has Emails?"}:::dec
    n21["Return Email Error1"]:::act
    n22["Sections To List"]:::act
    n23["Set LinkedIn Cookie"]:::act
    n24["Attendees to List"]:::act
    n25["Merge Attendee with Summaries"]:::act
    n26{"Has Email Address?"}:::dec
    n27{"Has LinkedIn URL?"}:::dec
    n28[/"Get Correspondance"/]:::sub
    n29["Merge"]:::act
    n30["Aggregate Attendees"]:::act
    n31["Activities To Array"]:::act
    n32["Extract Profile Metadata"]:::act
    n33["Activities To List"]:::act
    n34["APIFY Web Scraper"]:::act
    n35["Get Activity Details"]:::act
    n36["Get Sections"]:::act
    n37["Get About Section"]:::act
    n38["Get Activity Section"]:::act
    n39["Extract Activities"]:::act
    n40["Merge1"]:::act
    n41{"Is Scrape Successful?"}:::dec
    n42["Extract About"]:::act
    n43[/"Get LinkedIn Profile & Activity"/]:::sub
    n44>"Correspondance Recap Agent"]:::ai
    n45>"Attendee Research Agent"]:::ai
    n46>"LinkedIn Summarizer Agent"]:::ai
    n29 --> n25
    n40 --> n46
    n18 -->|email| n26
    n18 -->|linkedin| n27
    n20 -->|yes| n0
    n20 -->|no| n14
    n36 --> n37
    n36 --> n38
    n42 --> n40
    n16 --> n28
    n1 --> n44
    n11 --> n2
    n22 --> n36
    n34 --> n41
    n24 --> n16
    n24 --> n17
    n37 --> n42
    n27 -->|yes| n23
    n27 -->|no| n19
    n6 -.-> n44
    n33 --> n35
    n39 --> n33
    n28 --> n29
    n26 -->|yes| n7
    n26 -->|no| n21
    n8 -.-> n46
    n3 -.-> n4
    n9 -.-> n45
    n17 --> n43
    n31 --> n40
    n30 --> n45
    n23 --> n34
    n35 --> n31
    n38 --> n39
    n0 --> n1
    n41 -->|yes| n32
    n41 -->|no| n13
    n45 --> n10
    n7 --> n20
    n5 --> n18
    n32 --> n22
    n46 --> n12
    n44 --> n15
    n2 --> n4
    n4 --> n24
    n25 --> n30
    n43 --> n29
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

- E-04 'Get Message Contents' carries a credential id from another instance; reselect it after import
- E-04 'Check For Upcoming Meetings' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat Model2' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat Model' carries a credential id from another instance; reselect it after import
- E-04 'Get Last Correspondence' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat Model1' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat Model3' carries a credential id from another instance; reselect it after import
- E-04 'WhatsApp Business Cloud' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/WhatsApp/Automate%20Sales%20Meeting%20Prep%20with%20AI%20%26%20APIFY%20Sent%20To%20WhatsApp.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
