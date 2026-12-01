# AI Blog Writer Pipeline with Ollama

Uses Ollama local AI to research topics, create outlines, draft full blog posts, and edit them. Runs entirely locally with no API keys needed.

**Function:** Marketing / content and seo  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** core nodes only  
**AI:** none  
**Credentials to create:** none  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Manual Trigger"]):::trig
    n1["Set Blog Parameters"]:::act
    n2["1. Research Topic (Ollama)"]:::act
    n3["2. Create Outline (Ollama)"]:::act
    n4["3. Write Draft (Ollama)"]:::act
    n5["4. Edit & Polish (Ollama)"]:::act
    n6["Final Output"]:::act
    n0 --> n1
    n1 --> n2
    n2 --> n3
    n3 --> n4
    n4 --> n5
    n5 --> n6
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

- E-05 '1. Research Topic (Ollama)' has neither retry nor an error path
- E-05 '2. Create Outline (Ollama)' has neither retry nor an error path
- E-05 '3. Write Draft (Ollama)' has neither retry nor an error path
- E-05 '4. Edit & Polish (Ollama)' has neither retry nor an error path

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/AI%20Blog%20Writer%20Pipeline%20with%20Ollama.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
