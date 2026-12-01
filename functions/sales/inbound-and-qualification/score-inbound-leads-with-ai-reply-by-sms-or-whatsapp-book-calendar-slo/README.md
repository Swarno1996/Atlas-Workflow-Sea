# Score inbound leads with AI, reply by SMS or WhatsApp, book calendar slots and alert sales

Normalises leads from web forms, ad platforms and CRM webhooks with a 24 hour duplicate guard, scores them with AI, gives hot leads an instant SMS or WhatsApp reply, three calendar slots, a sales task and a Slack alert, and starts cooler leads on a nurture sequence; a second trigger takes voice agent call summaries.

**Function:** Sales / inbound and qualification  
**Tool:** n8n  
**Trigger:** webhook  
**Apps:** core nodes only  
**AI:** none  
**Credentials to create:** none  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Webhook: new lead (form / ad / GHL)"]):::trig
    n1(["Webhook: voice agent call ended (Retell / VAPI)"]):::trig
    n2["Config"]:::act
    n3[["Normalise + dedupe (24h)"]]:::code
    n4{"Not a duplicate?"}:::dec
    n5["AI: qualify lead"]:::act
    n6[["Merge lead + AI verdict"]]:::code
    n7["CRM: upsert contact (HubSpot / GHL)"]:::act
    n8[["Attach contact id"]]:::code
    n9{"Hot lead?"}:::dec
    n10["Reply in  60 s (SMS / WhatsApp / email)"]:::act
    n11["Calendar: next open slots"]:::act
    n12["Offer 3 slots"]:::act
    n13["CRM: task for sales rep (15 min SLA)"]:::act
    n14["Slack alert to sales"]:::act
    n15["Nurture: start 5-day sequence"]:::act
    n16["CRM: note with AI summary"]:::act
    n17[["Respond to webhook"]]:::code
    n18[["Skip duplicate"]]:::code
    n19["Config (calls)"]:::act
    n20[["Parse call payload"]]:::code
    n21["AI: summarise call + detect booking intent"]:::act
    n22["CRM: upsert caller"]:::act
    n23["CRM: call summary note"]:::act
    n24{"Appointment requested?"}:::dec
    n25["Calendar: slots"]:::act
    n26["Book first slot"]:::act
    n27["SMS confirmation"]:::act
    n28[["Respond (call)"]]:::code
    n29(["Error trigger"]):::trig
    n30["Alert ops (Slack)"]:::act
    n31["Config (errors)"]:::act
    n0 --> n2
    n2 --> n3
    n3 --> n4
    n4 -->|yes| n5
    n4 -->|no| n18
    n5 --> n6
    n6 --> n7
    n7 --> n8
    n8 --> n9
    n9 -->|yes| n10
    n9 -->|no| n15
    n10 --> n11
    n11 --> n12
    n12 --> n13
    n13 --> n14
    n14 --> n16
    n15 --> n16
    n16 --> n17
    n1 --> n19
    n19 --> n20
    n20 --> n21
    n21 --> n22
    n22 --> n23
    n23 --> n24
    n24 -->|yes| n25
    n24 -->|no| n28
    n25 --> n26
    n26 --> n27
    n27 --> n28
    n29 --> n31
    n31 --> n30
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

- E-06 webhook 'Webhook: new lead (form / ad / GHL)' has no authentication; add header auth or verify a signature in code
- E-06 webhook 'Webhook: voice agent call ended (Retell / VAPI)' has no authentication; add header auth or verify a signature in code
- E-05 'CRM: upsert contact (HubSpot / GHL)' has no timeout
- E-05 'Reply in < 60 s (SMS / WhatsApp / email)' has no timeout
- E-05 'Calendar: next open slots' has neither retry nor an error path
- E-05 'Calendar: next open slots' has no timeout
- E-05 'Offer 3 slots' has neither retry nor an error path
- E-05 'Offer 3 slots' has no timeout

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/Score%20inbound%20leads%20with%20AI%2C%20reply%20by%20SMS%20or%20WhatsApp%2C%20book%20calendar%20slots%20and%20alert%20sales.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
