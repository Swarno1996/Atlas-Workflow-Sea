# Qualify WhatsApp leads with an AI agent on the Meta Cloud API with handoff and follow-ups

Qualify WhatsApp leads with an AI agent on the Meta Cloud API with handoff and follow-ups Who it is for.

**Function:** Sales / inbound and qualification  
**Tool:** n8n  
**Trigger:** webhook  
**Apps:** core nodes only  
**AI:** none  
**Credentials to create:** none  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Webhook: Meta verification (GET)"]):::trig
    n1{"Verify token matches?"}:::dec
    n2["Respond hub.challenge (200)"]:::act
    n3["Respond 403 Forbidden"]:::act
    n4(["Webhook: WhatsApp inbound (Meta Cloud API)"]):::trig
    n5["Config"]:::act
    n6[["Verify signature, parse, dedupe, remember"]]:::code
    n7{"Route event"}:::dec
    n8["WhatsApp API: mark as read"]:::act
    n9["AI: intent and reply"]:::act
    n10[["Update conversation state + choose route"]]:::code
    n11["CRM: upsert contact (HubSpot / GHL)"]:::act
    n12["CRM: log inbound + AI reply"]:::act
    n13{"Intent route"}:::dec
    n14["WhatsApp API: send AI reply"]:::act
    n15["Calendar: next open slots"]:::act
    n16["WhatsApp API: send reply + 3 slots"]:::act
    n17["CRM: task, confirm booking (15 min SLA)"]:::act
    n18["Slack: alert sales (handoff)"]:::act
    n19["CRM: task, human callback"]:::act
    n20["WhatsApp API: send handoff message"]:::act
    n21["Respond 200 (message handled)"]:::act
    n22["Respond 200 (status ack)"]:::act
    n23["Respond 200 (duplicate ack)"]:::act
    n24["CRM: tag opted-out"]:::act
    n25["WhatsApp API: confirm opt-out"]:::act
    n26["Respond 200 (opt-out)"]:::act
    n27["Slack: ping owner (human owns chat)"]:::act
    n28["Respond 200 (handoff active, AI paused)"]:::act
    n29["Security: alert ops (forged request)"]:::act
    n30["Respond 401 (signature mismatch)"]:::act
    n31(["Schedule: every hour"]):::trig
    n32(["Webhook: run follow-ups now"]):::trig
    n33["Config (follow-ups)"]:::act
    n34[["Find quiet conversations"]]:::code
    n35{"Needs a nudge?"}:::dec
    n36{"Inside 24 h window?"}:::dec
    n37["WhatsApp API: free-form nudge"]:::act
    n38["WhatsApp API: approved template (outside window)"]:::act
    n39["CRM: note follow-up sent"]:::act
    n40[["Follow-up summary"]]:::code
    n41["No nudge needed"]:::act
    n42(["Error trigger"]):::trig
    n43["Alert ops (Slack)"]:::act
    n44["Config (errors)"]:::act
    n0 --> n1
    n1 -->|yes| n2
    n1 -->|no| n3
    n4 --> n5
    n5 --> n6
    n6 --> n7
    n7 -->|message| n8
    n7 -->|status| n22
    n7 -->|duplicate| n23
    n7 -->|optout| n24
    n7 -->|handoff_active| n27
    n7 -->|forged| n29
    n8 --> n9
    n9 --> n10
    n10 --> n11
    n11 --> n12
    n12 --> n13
    n13 -->|reply| n14
    n13 -->|booking| n15
    n13 -->|human| n18
    n15 --> n16
    n16 --> n17
    n18 --> n19
    n19 --> n20
    n14 --> n21
    n17 --> n21
    n20 --> n21
    n24 --> n25
    n25 --> n26
    n27 --> n28
    n29 --> n30
    n31 --> n33
    n32 --> n33
    n33 --> n34
    n34 --> n35
    n35 -->|yes| n36
    n35 -->|no| n41
    n36 -->|yes| n37
    n36 -->|no| n38
    n37 --> n39
    n38 --> n39
    n39 --> n40
    n41 --> n40
    n42 --> n44
    n44 --> n43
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

- E-06 webhook 'Webhook: Meta verification (GET)' has no authentication; add header auth or verify a signature in code
- E-06 webhook 'Webhook: WhatsApp inbound (Meta Cloud API)' has no authentication; add header auth or verify a signature in code
- E-05 'WhatsApp API: mark as read' has no timeout
- E-05 'AI: intent and reply' has no timeout
- E-05 'CRM: upsert contact (HubSpot / GHL)' has no timeout
- E-05 'CRM: log inbound + AI reply' has no timeout
- E-05 'WhatsApp API: send AI reply' has no timeout
- E-05 'Calendar: next open slots' has no timeout

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/WhatsApp/Qualify%20WhatsApp%20leads%20with%20an%20AI%20agent%20on%20the%20Meta%20Cloud%20API%20with%20handoff%20and%20follow-ups.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
