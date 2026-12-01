# Load Prompts from Github Repo and auto populate n8n expressions

Set The variables in your prompt here The repo is currently public for you to test with Replaces the values in the prompt with the variables in the 'setVars' Node If you're missing variables they will be listed here

**Function:** AI building blocks / model patterns  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** Github  
**AI:** AI nodes, LmChatOllama  
**Credentials to create:** githubApi, ollamaApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When clicking ‘Test workflow’"]):::trig
    n1["GitHub"]:::act
    n2["Extract from File"]:::act
    n3["setVars"]:::act
    n4[["replace variables"]]:::code
    n5{"If"}:::dec
    n6[["Check All Prompt Vars Present"]]:::code
    n7["SetPrompt"]:::act
    n8["Stop and Error"]:::act
    n9["Set Completed Prompt"]:::act
    n10>"AI Agent"]:::ai
    n11["Prompt Output"]:::act
    n12>"Ollama Chat Model"]:::ai
    n5 -->|yes| n4
    n5 -->|no| n8
    n1 --> n2
    n3 --> n1
    n10 --> n11
    n7 --> n6
    n2 --> n7
    n12 -.-> n10
    n4 --> n9
    n9 --> n10
    n6 --> n5
    n0 --> n3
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

- E-04 'GitHub' carries a credential id from another instance; reselect it after import
- E-04 'Ollama Chat Model' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/Fetch%20Dynamic%20Prompts%20from%20GitHub%20and%20Auto-Populate%20n8n%20Expressions%20in%20Prompt.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
