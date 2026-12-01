# AI: Summarize podcast episode and enhance using Wikipedia

Summarizes podcast episodes and enhances the summary with information from Wikipedia using AI.

**Function:** Personal productivity / messaging and notes  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** Gmail  
**AI:** AI nodes, OpenAI  
**Credentials to create:** gmailOAuth2, openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When clicking Execute Workflow"]):::trig
    n1[["Podcast Episode Transcript"]]:::code
    n2>"Workflow Input to JSON Document"]:::ai
    n3>"Recursive Character Text Splitter"]:::ai
    n4["Topics"]:::act
    n5>"Summarize Transcript"]:::ai
    n6>"GPT 4 - Extract"]:::ai
    n7>"Wikipedia1"]:::ai
    n8["Send Digest"]:::act
    n9[["Format topic text & title"]]:::code
    n10>"Structured Output Parser"]:::ai
    n11>"Extract Topics & Questions"]:::ai
    n12>"GPT3.5 - Research"]:::ai
    n13>"GPT3.5 - Summarize"]:::ai
    n14>"Research & Explain Topics"]:::ai
    n4 --> n14
    n7 -.-> n14
    n6 -.-> n11
    n12 -.-> n14
    n13 -.-> n5
    n5 --> n11
    n10 -.-> n11
    n9 --> n8
    n14 --> n9
    n11 --> n4
    n1 --> n5
    n2 -.-> n5
    n0 --> n1
    n3 -.-> n2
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

- E-04 'GPT 4 - Extract' carries a credential id from another instance; reselect it after import
- E-04 'Send Digest' carries a credential id from another instance; reselect it after import
- E-04 'GPT3.5 - Research' carries a credential id from another instance; reselect it after import
- E-04 'GPT3.5 - Summarize' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/AI_%20Summarize%20podcast%20episode%20and%20enhance%20using%20Wikipedia.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
