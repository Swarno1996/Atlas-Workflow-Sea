# Detect hallucinations using specialised Ollama model bespoke-minicheck

Build a summary This is useful to run it in an agentic workflow.

**Function:** AI building blocks / model patterns  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** core nodes only  
**AI:** AI nodes, LmChatOllama  
**Credentials to create:** ollamaApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0[["Code"]]:::code
    n1["Split Out1"]:::act
    n2>"Basic LLM Chain4"]:::ai
    n3>"Ollama Chat Model"]:::ai
    n4(["When clicking ‘Test workflow’"]):::trig
    n5["Edit Fields"]:::act
    n6["Merge"]:::act
    n7["Filter"]:::act
    n8(["When Executed by Another Workflow"]):::trig
    n9["Aggregate"]:::act
    n10["Merge1"]:::act
    n11>"Basic LLM Chain"]:::ai
    n12>"Ollama Model"]:::ai
    n0 --> n10
    n6 --> n7
    n7 --> n9
    n10 --> n1
    n9 --> n11
    n1 --> n6
    n1 --> n2
    n5 --> n0
    n5 --> n10
    n12 -.-> n11
    n2 --> n6
    n3 -.-> n2
    n8 --> n0
    n8 --> n10
    n4 --> n5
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

- E-04 'Ollama Chat Model' carries a credential id from another instance; reselect it after import
- E-04 'Ollama Model' carries a credential id from another instance; reselect it after import
- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/Detect%20hallucinations%20using%20specialised%20Ollama%20model%20bespoke-minicheck.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
