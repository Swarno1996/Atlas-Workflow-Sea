# GTM L2: Call prep on demand

A Langdock workflow, given as a build spec: Langdock workflows are built in its editor, so this folder holds the nodes and settings, not an import file. The graph lists the steps in build order; branches are in the spec.

**Function:** Sales / meetings and calls  
**Tool:** Langdock  
**Checked:** spec reviewed; the engine it calls is tested

```mermaid
flowchart LR
    s0["SDR asks for a brief<br/>Form Trigger"]
    s1["Get brief<br/>HTTP Request"]
    s2["Show brief<br/>Output"]
    s0 --> s1
    s1 --> s2
```

## Credit

gtm-prospecting-engine by Swarnadeep Bhattacharya (MIT): https://github.com/Swarno1996/gtm-prospecting-engine/tree/main/langdock
