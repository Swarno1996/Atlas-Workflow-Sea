# Generate Seedance videos with Vancine API and bounded polling

Submits a Seedance video generation task, polls its asynchronous status, and handles completion, failure, and bounded timeout paths.

**Function:** Marketing / creative and media  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** core nodes only  
**AI:** none  
**Credentials to create:** httpHeaderAuth  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["manualTrigger"]):::trig
    n1["setFields"]:::act
    n2["submitTask"]:::act
    n3["saveTaskId"]:::act
    n4["waitInterval"]:::act
    n5["pollTask"]:::act
    n6["carryState"]:::act
    n7["mergeResults"]:::act
    n8[["mergeState"]]:::code
    n9{"ifCompleted"}:::dec
    n10["outputResult"]:::act
    n11{"ifFailed"}:::dec
    n12["failNode"]:::act
    n13{"ifTimeout"}:::dec
    n14["timeoutFail"]:::act
    n15["continuePolling"]:::act
    n0 --> n1
    n1 --> n2
    n2 --> n3
    n3 --> n4
    n4 --> n5
    n4 --> n6
    n5 --> n7
    n6 --> n7
    n7 --> n8
    n8 --> n9
    n9 -->|yes| n10
    n9 -->|no| n11
    n11 -->|yes| n12
    n11 -->|no| n13
    n13 -->|yes| n14
    n13 -->|no| n15
    n15 --> n4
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

- E-05 'submitTask' has neither retry nor an error path
- E-05 'submitTask' has no timeout
- E-05 'pollTask' has neither retry nor an error path
- E-05 'pollTask' has no timeout
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Other_Integrations_and_Use_Cases/Generate%20Seedance%20videos%20with%20Vancine%20API%20and%20bounded%20polling.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
