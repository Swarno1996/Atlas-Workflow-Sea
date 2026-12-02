# GTM L3: Call notes triage to CRM

A Langdock workflow, given as a build spec: Langdock workflows are built in its editor, so this folder holds the nodes and settings, not an import file. The graph lists the steps in build order; branches are in the spec.

**Function:** Sales / meetings and calls  
**Tool:** Langdock  
**Checked:** spec reviewed; the engine it calls is tested

```mermaid
flowchart LR
    s0["Call logged<br/>Webhook Trigger"]
    s1["Classify call<br/>Agent"]
    s2["Confident?<br/>Condition"]
    s3["Write outcome to CRM<br/>HTTP Request"]
    s4["Ask the SDR<br/>Notification"]
    s0 --> s1
    s1 --> s2
    s2 --> s3
    s3 --> s4
```

## Credit

gtm-prospecting-engine by Swarnadeep Bhattacharya (MIT): https://github.com/Swarno1996/gtm-prospecting-engine/tree/main/langdock
