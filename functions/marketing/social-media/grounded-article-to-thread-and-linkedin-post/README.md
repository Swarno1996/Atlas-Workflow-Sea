# Grounded Article to Thread and LinkedIn Post

Turns a pasted article or transcript into a numbered X/Twitter thread and a LinkedIn post, with every fact grounded in the source text. Flags thin input for human review instead of padding filler.

**Function:** Marketing / social media  
**Tool:** n8n  
**Trigger:** formTrigger  
**Apps:** core nodes only  
**AI:** AI nodes, OpenAI  
**Credentials to create:** openAiApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["Article Form"]):::trig
    n1>"Repurpose Content"]:::ai
    n2>"Chat Model"]:::ai
    n3["Show Posts"]:::act
    n0 --> n1
    n1 --> n3
    n2 -.-> n1
    classDef trig fill:#efe5cf,stroke:#2a2018,color:#2a2018
    classDef dec fill:#fff8e8,stroke:#9a2a1c,color:#2a2018
    classDef code fill:#e6efe9,stroke:#2f5d50,color:#1d332c
    classDef store fill:#e9e4f2,stroke:#4b3d78,color:#2a2240
    classDef sub fill:#e3edf5,stroke:#2b4f6e,color:#1c3247
    classDef ai fill:#f6e7e1,stroke:#9a2a1c,color:#3d1a12
    classDef act fill:#ffffff,stroke:#6b5f50,color:#2a2018
```

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Instagram_Twitter_Social_Media/Grounded%20Article%20to%20Thread%20and%20LinkedIn%20Post.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
