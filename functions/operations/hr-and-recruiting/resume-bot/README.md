# Resume Bot

An AI-powered resume and cover letter assistant on Telegram that parses PDF resumes, updates user profiles in Supabase, and compiles tailored LaTeX resumes via SSH.

**Function:** Operations, HR and finance / hr and recruiting  
**Tool:** n8n  
**Trigger:** telegramTrigger  
**Apps:** Ssh, Supabase, Telegram  
**AI:** AI nodes, OpenAI  
**Credentials to create:** openAiApi, sshPassword, supabaseApi, telegramApi  
**Checked:** lint and import

```mermaid
flowchart LR
    n0["Send PDF Error Message"]:::act
    n1(["Telegram Trigger"]):::trig
    n2["Supabase Fetch by ID"]:::act
    n3[["Assess Master Profile"]]:::code
    n4{"Command Router"}:::dec
    n5[["Format Profile View"]]:::code
    n6["Telegram View Reply"]:::act
    n7[["Generate LaTeX"]]:::code
    n8["Write LaTeX File"]:::act
    n9[["Decode PDF Binary"]]:::code
    n10["Send PDF (Telegram)"]:::act
    n11["Send LaTeX Source (Telegram)"]:::act
    n12[["Reattach Binary"]]:::code
    n13["Extract PDF Text"]:::act
    n14[["Format PDF Prompt"]]:::code
    n15[["Format Chat Prompt"]]:::code
    n16>"AI Agent"]:::ai
    n17>"Window Buffer Memory"]:::ai
    n18[["Parse JSON"]]:::code
    n19{"Profile Updated?"}:::dec
    n20{"Row Exists?"}:::dec
    n21["Supabase Update"]:::act
    n22["Supabase Create"]:::act
    n23["Telegram Chat Reply"]:::act
    n24["Read PDF Base64"]:::act
    n25>"Ollama"]:::ai
    n26[["Format JD Prompt"]]:::code
    n27>"AI JD Agent"]:::ai
    n28>"Ollama JD"]:::ai
    n29[["Parse JD JSON"]]:::code
    n30["Supabase Save Tailored"]:::act
    n31["Telegram Optimize Reply"]:::act
    n32[["Format JD View"]]:::code
    n33["Telegram JD View Reply"]:::act
    n34["Telegram Info Reply"]:::act
    n35["Send Update Wait Msg"]:::act
    n36{"If Compile Success"}:::dec
    n37[["Format Fix LaTeX Prompt"]]:::code
    n38>"AI Fix LaTeX Agent"]:::ai
    n39>"Ollama Fix LaTeX Model"]:::ai
    n40[["Base64 Encode Fixed LaTeX"]]:::code
    n41["Write LaTeX File (Retry)"]:::act
    n42{"If Retry Success"}:::dec
    n43["Send Compile Error Msg"]:::act
    n44[["Check Cover Letter Profile"]]:::code
    n45{"If CL Profile Exists"}:::dec
    n46["Send CL Error Msg"]:::act
    n47>"AI Cover Letter Agent"]:::ai
    n48>"Ollama CL Model"]:::ai
    n49[["Generate LaTeX Cover Letter"]]:::code
    n50["Compile Cover Letter"]:::act
    n51{"If CL Compile Success"}:::dec
    n52["Send CL Compile Error"]:::act
    n53[["Decode CL PDF Binary"]]:::code
    n54["Send CL PDF (Telegram)"]:::act
    n55["Send Resume Compile Wait Msg"]:::act
    n56["Send Optimize Wait Msg"]:::act
    n57["Send CL Wait Msg"]:::act
    n58{"Chat Profile Sufficient?"}:::dec
    n59["Telegram Chat Reply (No Buttons)"]:::act
    n60["Greeting Reply"]:::act
    n61["Profile Incomplete Reply"]:::act
    n62["Supabase Fetch by Username"]:::act
    n63[["Supabase Fetch"]]:::code
    n64{"Check Migration Needed"}:::dec
    n65["Supabase Migrate ID"]:::act
    n66["Send PDF Wait Msg"]:::act
    n67>"Classifier Model"]:::ai
    n68>"Intent Classifier"]:::ai
    n69[["Parse Intent"]]:::code
    n70{"Is Query Intent?"}:::dec
    n71["Send Query Wait Msg"]:::act
    n72>"Query Agent"]:::ai
    n73["Send Query Reply"]:::act
    n74>"Classifier Model1"]:::ai
    n75[["Format Query Context"]]:::code
    n76["Send Analyze Wait Msg"]:::act
    n77[["Format ATS Context"]]:::code
    n78>"ATS Gap Agent"]:::ai
    n79>"Ollama ATS Model"]:::ai
    n80["Send ATS Reply"]:::act
    n81[["Safe Profile Merge"]]:::code
    n82{"Has LaTeX Content?"}:::dec
    n83["Send LaTeX Error Reply"]:::act
    n84["Send Media Guard Reply"]:::act
    n85["Supabase Clear Profile"]:::act
    n86["Send Telegram Clear Success"]:::act
    n87>"Cerebras Fallback"]:::ai
    n88>"Cerebras Query Fallback"]:::ai
    n89>"Cerebras Classifier Fallback"]:::ai
    n90>"Cerebras LaTeX Fallback"]:::ai
    n91>"Cerebras JD Fallback"]:::ai
    n92>"Cerebras CL Fallback"]:::ai
    n93>"Cerebras ATS Fallback"]:::ai
    n94[["Split Query Reply"]]:::code
    n95[["Split ATS Reply"]]:::code
    n96["Send Optimize Warning"]:::act
    n97["Send Analyze Warning"]:::act
    n1 --> n2
    n2 --> n62
    n3 --> n4
    n4 -->|greeting| n60
    n4 -->|info| n34
    n4 -->|profileIncomplete| n61
    n4 -->|mediaGuard| n84
    n4 -->|view| n5
    n4 -->|clear| n85
    n4 -->|pdf| n66
    n4 -->|chat| n68
    n4 -->|download| n55
    n4 -->|downloadOptimized| n55
    n4 -->|optimize| n56
    n4 -->|viewOptimized| n32
    n4 -->|coverletter| n44
    n4 -->|analyze| n76
    n4 -->|optimizeNoJd| n96
    n4 -->|analyzeNoJd| n97
    n5 --> n6
    n7 --> n82
    n8 --> n36
    n9 --> n10
    n9 --> n11
    n12 --> n13
    n13 --> n14
    n13 --> n0
    n14 --> n16
    n15 --> n16
    n16 --> n18
    n17 -.-> n16
    n18 --> n81
    n19 -->|yes| n20
    n19 -->|no| n58
    n20 -->|yes| n21
    n20 -->|no| n22
    n21 --> n58
    n22 --> n58
    n24 --> n9
    n25 -.-> n16
    n26 --> n27
    n27 --> n29
    n28 -.-> n27
    n29 --> n30
    n30 --> n31
    n32 --> n33
    n35 --> n15
    n36 -->|yes| n24
    n36 -->|no| n37
    n37 --> n38
    n38 --> n40
    n39 -.-> n38
    n40 --> n41
    n41 --> n42
    n42 -->|yes| n24
    n42 -->|no| n43
    n44 --> n45
    n45 -->|yes| n57
    n45 -->|no| n46
    n47 --> n49
    n48 -.-> n47
    n49 --> n50
    n50 --> n51
    n51 -->|yes| n53
    n51 -->|no| n52
    n53 --> n54
    n55 --> n7
    n56 --> n26
    n57 --> n47
    n58 -->|yes| n23
    n58 -->|no| n59
    n62 --> n63
    n63 --> n64
    n64 -->|yes| n65
    n64 -->|no| n3
    n65 --> n3
    n66 --> n12
    n67 -.-> n72
    n68 --> n69
    n69 --> n70
    n70 -->|yes| n71
    n70 -->|no| n35
    n71 --> n75
    n72 --> n94
    n74 -.-> n68
    n75 --> n72
    n76 --> n77
    n77 --> n78
    n78 --> n95
    n79 -.-> n78
    n81 --> n19
    n82 -->|yes| n8
    n82 -->|no| n83
    n85 --> n86
    n87 -.-> n16
    n88 -.-> n72
    n89 -.-> n68
    n90 -.-> n38
    n91 -.-> n27
    n92 -.-> n47
    n93 -.-> n78
    n94 --> n73
    n95 --> n80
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

- E-04 'Send PDF Error Message' carries a credential id from another instance; reselect it after import
- E-04 'Telegram Trigger' carries a credential id from another instance; reselect it after import
- E-04 'Supabase Fetch by ID' carries a credential id from another instance; reselect it after import
- E-04 'Telegram View Reply' carries a credential id from another instance; reselect it after import
- E-04 'Write LaTeX File' carries a credential id from another instance; reselect it after import
- E-04 'Send PDF (Telegram)' carries a credential id from another instance; reselect it after import
- E-04 'Send LaTeX Source (Telegram)' carries a credential id from another instance; reselect it after import
- E-04 'Supabase Update' carries a credential id from another instance; reselect it after import

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Telegram/ResumeBot.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
