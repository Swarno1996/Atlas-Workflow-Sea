# Route spend requests to approvers by threshold with deputies, reminders and escalation

Picks the approval tier by request type and amount, routes to the named deputy when the approver is out of office, never lets a requester approve their own request, validates each decision callback so only the current approver can decide once, and escalates anything past the SLA on an hourly sweep.

**Function:** Operations, HR and finance / finance  
**Tool:** n8n  
**Trigger:** webhook  
**Apps:** core nodes only  
**AI:** none  
**Credentials to create:** none  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Webhook: approval request (form, ERP or Slack)"]):::trig
    n1["Config"]:::act
    n2["HR: who is out of office"]:::act
    n3[["Apply policy: threshold, approver, deputy"]]:::code
    n4{"Auto approved?"}:::dec
    n5["Approvals: log decision (auto)"]:::act
    n6["Send approval request (Slack, email)"]:::act
    n7["Notify requester"]:::act
    n8[["Outcome"]]:::code
    n9["Respond 200 (request routed)"]:::act
    n10(["Webhook: decision received (Slack button)"]):::trig
    n11["Config (decisions)"]:::act
    n12[["Validate decision"]]:::code
    n13{"Decision valid?"}:::dec
    n14["Approvals: log decision"]:::act
    n15["Respond 200 (decision recorded)"]:::act
    n16["Respond 409 (invalid decision)"]:::act
    n17(["Schedule: every hour"]):::trig
    n18(["Webhook: run escalation sweep now"]):::trig
    n19["Config (sweep)"]:::act
    n20["Approvals: pending past SLA"]:::act
    n21[["Pick overdue requests"]]:::code
    n22{"Anything overdue?"}:::dec
    n23["Escalate to deputy or CEO (Slack)"]:::act
    n24["Approvals: log escalation"]:::act
    n25[["Sweep summary"]]:::code
    n26["Respond 200 (sweep done)"]:::act
    n27(["Error trigger"]):::trig
    n28["Config (errors)"]:::act
    n29["Alert ops (Slack)"]:::act
    n0 --> n1
    n1 --> n2
    n2 --> n3
    n3 --> n4
    n4 -->|yes| n5
    n4 -->|no| n6
    n5 --> n7
    n6 --> n7
    n7 --> n8
    n8 --> n9
    n10 --> n11
    n11 --> n12
    n12 --> n13
    n13 -->|yes| n14
    n13 -->|no| n16
    n14 --> n15
    n17 --> n19
    n18 --> n19
    n19 --> n20
    n20 --> n21
    n21 --> n22
    n22 -->|yes| n23
    n22 -->|no| n25
    n23 --> n24
    n24 --> n25
    n25 --> n26
    n27 --> n28
    n28 --> n29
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

- E-06 webhook 'Webhook: approval request (form, ERP or Slack)' has no authentication; add header auth or verify a signature in code
- E-05 'HR: who is out of office' has no timeout
- E-05 'Approvals: log decision (auto)' has no timeout
- E-05 'Send approval request (Slack, email)' has no timeout
- E-05 'Notify requester' has no timeout
- E-06 webhook 'Webhook: decision received (Slack button)' has no authentication; add header auth or verify a signature in code
- E-05 'Approvals: log decision' has no timeout
- E-06 webhook 'Webhook: run escalation sweep now' has no authentication; add header auth or verify a signature in code

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Other_Integrations_and_Use_Cases/Route%20spend%20requests%20to%20approvers%20by%20threshold%20with%20deputies%2C%20reminders%20and%20escalation.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
