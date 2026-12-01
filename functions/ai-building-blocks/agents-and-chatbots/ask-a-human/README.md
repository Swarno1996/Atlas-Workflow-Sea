# Ask a human

Ask a human. See the sticky notes in the workflow for setup.

**Function:** AI building blocks / agents and chatbots  
**Tool:** n8n  
**Trigger:** executeWorkflowTrigger  
**Apps:** Slack  
**AI:** AI nodes, OpenAI  
**Credentials to create:** openAiApi, slackApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0>"Window Buffer Memory"]:::ai
    n1>"Not sure?"]:::ai
    n2(["Execute Workflow Trigger"]):::trig
    n3(["Chat Trigger"]):::trig
    n4[["Prompt the user to provide an email"]]:::code
    n5[["Confirm that we've messaged a human"]]:::code
    n6>"AI Agent"]:::ai
    n7{"Check if user has provided email"}:::dec
    n8["Message Slack for help"]:::act
    n9>"GPT4"]:::ai
    n9 -.-> n6
    n1 -.-> n6
    n3 --> n6
    n0 -.-> n6
    n8 --> n5
    n2 --> n7
    n7 -->|yes| n8
    n7 -->|no| n4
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

- E-09 settings.executionOrder is not v1

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/OpenAI_and_LLMs/Ask%20a%20human%20for%20help%20when%20the%20AI%20doesn_t%20know%20the%20answer.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
