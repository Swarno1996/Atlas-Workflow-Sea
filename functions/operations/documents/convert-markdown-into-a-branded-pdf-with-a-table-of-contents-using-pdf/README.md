# Convert Markdown into a branded PDF with a table of contents using PDFMint

Receives Markdown over a webhook, numbers the headings, builds a table of contents from those same numbers, skips headings inside fenced code blocks, and returns a branded PDF with a running header, page numbers and an optional watermark. Checks the remaining render quota before spending it and answers a bad request with 422 instead of an empty PDF. Requires the verified n8n-nodes-pdfmint community node and a PDFMint API key; no AI model.

**Function:** Operations, HR and finance / documents  
**Tool:** n8n  
**Trigger:** webhook  
**Apps:** PdfMint  
**AI:** none  
**Credentials to create:** pdfMintApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Receive the Markdown document"]):::trig
    n1["Set your document branding"]:::act
    n2{"Check the request is usable"}:::dec
    n3["Check remaining quota"]:::act
    n4{"Is there quota left?"}:::dec
    n5[["Build the cover, contents and body"]]:::code
    n6["Render the Markdown as PDF"]:::act
    n7{"Did the render succeed?"}:::dec
    n8["Return the PDF"]:::act
    n9["Explain what went wrong"]:::act
    n10["Return the error as JSON"]:::act
    n0 --> n1
    n1 --> n2
    n2 -->|yes| n3
    n2 -->|no| n9
    n3 --> n4
    n4 -->|yes| n5
    n4 -->|no| n9
    n5 --> n6
    n6 --> n7
    n7 -->|yes| n8
    n7 -->|no| n9
    n9 --> n10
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

- E-06 webhook 'Receive the Markdown document' has no authentication; add header auth or verify a signature in code
- E-04 'Check remaining quota' carries a credential id from another instance; reselect it after import
- E-04 'Render the Markdown as PDF' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/PDF_and_Document_Processing/Convert%20Markdown%20into%20a%20branded%20PDF%20with%20a%20table%20of%20contents%20using%20PDFMint.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
