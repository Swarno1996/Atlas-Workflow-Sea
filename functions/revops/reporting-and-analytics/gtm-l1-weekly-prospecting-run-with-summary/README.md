# GTM L1: Weekly prospecting run with summary

A Langdock workflow, given as a build spec: Langdock workflows are built in its editor, so this folder holds the nodes and settings, not an import file. The graph lists the steps in build order; branches are in the spec.

**Function:** Revenue operations and data / reporting and analytics  
**Tool:** Langdock  
**Checked:** spec reviewed; the engine it calls is tested

```mermaid
flowchart LR
    s0["Monday 07:00<br/>Scheduled Trigger"]
    s1["Run prospecting<br/>HTTP Request"]
    s2["Check run<br/>Condition"]
    s3["Write summary<br/>Agent"]
    s4["Send to sales lead<br/>Notification           or a Slack or Outlook action"]
    s5["Notify failure<br/>Notification"]
    s0 --> s1
    s1 --> s2
    s2 --> s3
    s3 --> s4
    s4 --> s5
```

## Credit

gtm-prospecting-engine by Swarnadeep Bhattacharya (MIT): https://github.com/Swarno1996/gtm-prospecting-engine/tree/main/langdock
