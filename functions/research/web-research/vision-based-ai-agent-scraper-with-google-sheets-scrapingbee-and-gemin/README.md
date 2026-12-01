# Vision-Based AI Agent Scraper - with Google Sheets, ScrapingBee, and Gemini

Vision-Based AI Agent Scraper - with Google Sheets, ScrapingBee, and Gemini. See the sticky notes in the workflow for setup.

**Function:** Research and intelligence / web research  
**Tool:** n8n  
**Trigger:** manualTrigger  
**Apps:** Google Sheets  
**AI:** AI nodes, Google Gemini  
**Credentials to create:** googleApi, googlePalmApi, googleSheetsOAuth2Api  
**Checked:** lint and import

```mermaid
flowchart LR
    n0(["When clicking ‘Test workflow’"]):::trig
    n1["ScrapingBee- Get page HTML"]:::act
    n2>"Structured Output Parser"]:::ai
    n3>"Google Gemini Chat Model"]:::ai
    n4["Split Out"]:::act
    n5["Google Sheets - Get list of URLs"]:::act
    n6["Set fields"]:::act
    n7["ScrapingBee - Get page screenshot"]:::act
    n8>"HTML-based Scraping Tool"]:::ai
    n9["Google Sheets - Create Rows"]:::act
    n10>"Vision-based Scraping Agent"]:::ai
    n11(["HTML-Scraping Tool"]):::trig
    n12["Set fields - from AI agent query"]:::act
    n13["HTML to Markdown"]:::act
    n4 --> n9
    n6 --> n7
    n11 --> n12
    n3 -.-> n10
    n8 -.-> n10
    n2 -.-> n10
    n1 --> n13
    n10 --> n4
    n5 --> n6
    n12 --> n1
    n7 --> n10
    n0 --> n5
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

- E-05 'ScrapingBee- Get page HTML' has neither retry nor an error path
- E-05 'ScrapingBee- Get page HTML' has no timeout
- E-05 'ScrapingBee - Get page screenshot' has neither retry nor an error path
- E-05 'ScrapingBee - Get page screenshot' has no timeout

## Credit

community n8n template, from the awesome-n8n-templates collection by Enes Cingoz (CC BY 4.0); many first published in the n8n.io template library. Original: https://github.com/enescingoz/awesome-n8n-templates/blob/main/Google_Drive_and_Google_Sheets/%E2%9C%A8%20Vision-Based%20AI%20Agent%20Scraper%20-%20with%20Google%20Sheets%2C%20ScrapingBee%2C%20and%20Gemini.json

License: CC BY 4.0. Changes here: credential ids, pinned data and instance ids removed; nothing else.
