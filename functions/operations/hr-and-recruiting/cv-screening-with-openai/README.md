# CV Screening with OpenAI

CV Screening with OpenAI. See the sticky notes in the workflow for setup.

**Function:** Operations, HR and finance / hr and recruiting  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** core nodes only  
**AI:** none  
**Credentials to create:** openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0["Extract Document PDF"]:::act
    n1["Download File"]:::act
    n2(["When clicking ‘Test workflow’"]):::trig
    n3["OpenAI - Analyze CV"]:::act
    n4["Set Variables"]:::act
    n5["Parsed JSON"]:::act
    n1 --> n0
    n4 --> n1
    n3 --> n5
    n0 --> n3
    n2 --> n4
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

- E-05 'Download File' has neither retry nor an error path
- E-05 'Download File' has no timeout
- E-04 'OpenAI - Analyze CV' carries a credential id from another instance; reselect it after import
- E-05 'OpenAI - Analyze CV' has neither retry nor an error path
- E-05 'OpenAI - Analyze CV' has no timeout
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/HR_and_Recruitment/CV%20Screening%20with%20OpenAI.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
