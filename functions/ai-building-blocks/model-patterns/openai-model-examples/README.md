# OpenAI-model-examples

The old way of using text completion and text edit Davinci model is 10 times more expensive then ChatGPT, consider switching to the new API: https://openai.com/blog/introducing-chatgpt-and-whisper-apis Whisper-1 example Prepare your audio f

**Function:** AI building blocks / model patterns  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** OpenAI, ReadBinaryFiles  
**AI:** none  
**Credentials to create:** openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When clicking Execute Workflow"]):::trig
    n1["davinci-003-complete"]:::act
    n2["ChatGPT-ex2"]:::act
    n3["davinci-003-edit"]:::act
    n4["ChatGPT-ex1.1"]:::act
    n5["ChatGPT-ex1.2"]:::act
    n6[["Text-example"]]:::code
    n7[["Code-ex3.1"]]:::code
    n8["ChatGPT-ex3.1"]:::act
    n9["ChatGPT-ex3.2"]:::act
    n10["DALLE-ex3.3"]:::act
    n11["ChatGPT-ex4"]:::act
    n12["Set-ex4"]:::act
    n13["HTML-ex4"]:::act
    n14["ChatGPT-ex"]:::act
    n15["LoadMP3"]:::act
    n16["Whisper-transcribe"]:::act
    n15 --> n16
    n12 --> n11
    n7 --> n8
    n11 --> n13
    n6 --> n1
    n6 --> n4
    n6 --> n2
    n6 --> n7
    n4 --> n5
    n8 --> n9
    n9 --> n10
    n16 --> n6
    n1 --> n3
    n0 --> n15
    n0 --> n12
    n0 --> n14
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

- E-04 'davinci-003-complete' carries a credential id from another instance; reselect it after import
- E-04 'ChatGPT-ex2' carries a credential id from another instance; reselect it after import
- E-04 'davinci-003-edit' carries a credential id from another instance; reselect it after import
- E-04 'ChatGPT-ex1.1' carries a credential id from another instance; reselect it after import
- E-04 'ChatGPT-ex1.2' carries a credential id from another instance; reselect it after import
- E-04 'ChatGPT-ex3.1' carries a credential id from another instance; reselect it after import
- E-05 'ChatGPT-ex3.1' has neither retry nor an error path
- E-05 'ChatGPT-ex3.1' has no timeout

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/OpenAI%20examples_%20ChatGPT%2C%20DALLE-2%2C%20Whisper-1%20%E2%80%93%205-in-1.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
