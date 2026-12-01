# Dynamically generate HTML page from user request using OpenAI Structured Output

Generate HTML from user query HTTP Request node - Send the user query to OpenAI, with a defined JSON response format - using HTTP Request node as it has not yet been implemented in the OpenAI nodes - The response format is inspired by the S

**Function:** AI building blocks / model patterns  
**Tool:** n8n  
**Trigger:** webhook  
**Apps:** core nodes only  
**AI:** AI nodes  
**Credentials to create:** openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0["Respond to Webhook"]:::act
    n1["Open AI - Using Structured Output"]:::act
    n2>"OpenAI - JSON to HTML"]:::ai
    n3["Format the HTML result"]:::act
    n4(["Webhook"]):::trig
    n4 --> n1
    n2 --> n3
    n3 --> n0
    n1 --> n2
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

- E-04 'Open AI - Using Structured Output' carries a credential id from another instance; reselect it after import
- E-05 'Open AI - Using Structured Output' has neither retry nor an error path
- E-05 'Open AI - Using Structured Output' has no timeout
- E-04 'OpenAI - JSON to HTML' carries a credential id from another instance; reselect it after import
- E-06 webhook 'Webhook' has no authentication; add header auth or verify a signature in code

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/Dynamically%20generate%20a%20webpage%20from%20user%20request%20using%20OpenAI%20Structured%20Output.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
