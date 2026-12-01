# Extract license plate number from image uploaded via an n8n form

This workflow extracts license plate numbers from images uploaded via an n8n form using a Vision Language Model, then displays the extracted information.

**Function:** AI building blocks / vision and media  
**Tool:** n8n  
**Trigger:** formTrigger  
**Apps:** core nodes only  
**AI:** AI nodes, LmChatOpenRouter  
**Credentials to create:** openRouterApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0>"Basic LLM Chain"]:::ai
    n1["FormResultPage"]:::act
    n2>"OpenRouter LLM"]:::ai
    n3["Settings"]:::act
    n4(["FromTrigger"]):::trig
    n3 --> n0
    n4 --> n3
    n2 -.-> n0
    n0 --> n1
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

- E-04 'OpenRouter LLM' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/PDF_and_Document_Processing/Extract%20license%20plate%20number%20from%20image%20uploaded%20via%20an%20n8n%20form.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
