# GitHub Stars and Dev.to Engagement Monitor

Checks GitHub repo stars/forks/open issues and dev.to article reactions/comments on a schedule, compiling them into one record per run — for tracking whether anyone noticed what you shipped without opening five tabs. Easy to extend: duplicate an HTTP node per repo/article you want to track.

**Function:** Marketing / web analytics  
**Tool:** n8n  
**Trigger:** scheduleTrigger  
**Apps:** core nodes only  
**AI:** none  
**Credentials to create:** none  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Every 12 Hours"]):::trig
    n1["GitHub Repo 1"]:::act
    n2["GitHub Repo 2"]:::act
    n3["dev.to Article 1"]:::act
    n4[["Compile Summary"]]:::code
    n0 --> n1
    n1 --> n2
    n2 --> n3
    n3 --> n4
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

- E-05 'GitHub Repo 1' has neither retry nor an error path
- E-05 'GitHub Repo 1' has no timeout
- E-05 'GitHub Repo 2' has neither retry nor an error path
- E-05 'GitHub Repo 2' has no timeout
- E-05 'dev.to Article 1' has neither retry nor an error path
- E-05 'dev.to Article 1' has no timeout

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/devops/GitHub%20Stars%20and%20Dev.to%20Engagement%20Monitor.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
