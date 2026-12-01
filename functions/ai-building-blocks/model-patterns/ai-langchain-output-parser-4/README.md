# [AI/LangChain] Output Parser 4

Parser which defines the output format and which gets used to validate the output The LLM which gets used to try to autofix the output in case it was not valid The LLM to process the original prompt Autofixing parser which tries to fix inva

**Function:** AI building blocks / model patterns  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** core nodes only  
**AI:** AI nodes, OpenAI  
**Credentials to create:** openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When clicking Execute Workflow"]):::trig
    n1["Prompt"]:::act
    n2>"LLM Chain"]:::ai
    n3>"Structured Output Parser"]:::ai
    n4>"Auto-fixing Output Parser"]:::ai
    n5>"OpenAI Chat Model"]:::ai
    n6>"OpenAI Chat Model1"]:::ai
    n1 --> n2
    n5 -.-> n2
    n6 -.-> n4
    n3 -.-> n4
    n4 -.-> n2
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

- E-04 'OpenAI Chat Model' carries a credential id from another instance; reselect it after import
- E-04 'OpenAI Chat Model1' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/Force%20AI%20to%20use%20a%20specific%20output%20format.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
