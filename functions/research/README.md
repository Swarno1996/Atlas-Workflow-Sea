# Research and intelligence

Market, competitor and web research.

27 entries. Lens: GTM. Back to the [map](../../README.md).

| Area | Entries |
|---|---|
| [competitor and market](#competitor-and-market) | 7 |
| [web research](#web-research) | 20 |

## Competitor and market

| Workflow | What it does | Tool | Apps | Checked |
|---|---|---|---|---|
| [Competitors Analysis - Perplexity Pro API Integration](https://github.com/josepino/n8n-competitor-analysis) (linked) |  | n8n |  | linked only |
| [GTM-01 Competitor brief](competitor-and-market/gtm-01-competitor-brief/README.md) | Weekly cited brief on each competitor, with what changed since last week first. Snapshots are kept, so change is measured, not guessed. | n8n | DataTable; Gmail | unit and import |
| [GTM-12 Hiring signal watch](competitor-and-market/gtm-12-hiring-signal-watch/README.md) | Daily read of public job boards (Greenhouse, Lever, Ashby) for target accounts. New roles that match your buyer personas become signals for GTM-02... | n8n | DataTable; Slack | unit and e2e |
| [HN Who is Hiring Scrape](competitor-and-market/hn-who-is-hiring-scrape/README.md) | HN Who is Hiring Scrape. See the sticky notes in the workflow for setup. | n8n | Airtable | lint and import |
| [PODCAST - LOCAL MARKET RESEARCH](https://github.com/the-vibe-marketers/local_market_research_n8n) (linked) | Data input + Google Map scraping Categorizing data and filtering thew ones we need to calulate score cards for market research Calculating scores... | n8n |  | linked only |
| [PODCAST - Newsletter creation workflow](https://github.com/the-vibe-marketers/local_market_research_n8n) (linked) | Chat with AI agent that helps you do deep research on NL angles and topics Creates and stores Research for each chat AI agent that helps you create... | n8n |  | linked only |
| [Watch competitor hiring across four ATS job boards](competitor-and-market/watch-competitor-hiring-across-four-ats-job-boards/README.md) | Reads the Greenhouse, Lever, Ashby and SmartRecruiters boards of the companies you list every morning and reports only the adverts that are new... | n8n | Apify; Slack | lint and import |

## Web research

| Workflow | What it does | Tool | Apps | Checked |
|---|---|---|---|---|
| [AI agent that can scrape webpages](web-research/ai-agent-that-can-scrape-webpages/README.md) | AI agent for web scraping. | n8n | AI nodes; OpenAI | lint and import |
| [AI Crew to Automate Fundamental Stock Analysis - Q&A Workflow](web-research/ai-crew-to-automate-fundamental-stock-analysis-q-a-workflow/README.md) | Stock analysis automation. | n8n | Google Drive | lint and import |
| [AI Powered Web Scraping with Jina, Google Sheets and OpenAI _ the...](web-research/ai-powered-web-scraping-with-jina-google-sheets-and-openai-the-easy-wa/README.md) | Start here: Step-by Step Youtube Tutorial :star: !AI Powered Web Scraping : the EASY way with n8n and Jina.ai (no-code!) Google Sheet Example | n8n | Google Sheets | lint and import |
| [AI-Powered Information Monitoring with OpenAI, Google Sheets, Jina...](web-research/ai-powered-information-monitoring-with-openai-google-sheets-jina-ai-an/README.md) | Monitors RSS feeds, summarizes articles with OpenAI and Jina AI, classifies them, and sends formatted notifications to Slack, enabling AI-powered... | n8n | Google Sheets; RssFeedRead; Slack | lint and import |
| [Analyse papers from Hugging Face with AI and store them in Notion](web-research/analyse-papers-from-hugging-face-with-ai-and-store-them-in-notion/README.md) | Automatically fetches and analyzes papers from Hugging Face, extracts key information using AI, and stores the structured data in a Notion database. | n8n | Notion | lint and import |
| [Automate Screenshots with URLbox & Analyze with AI](web-research/automate-screenshots-with-urlbox-analyze-with-ai/README.md) | Takes screenshots of webpages and analyzes them using AI. | n8n | AI nodes | lint and import |
| [Conversational Interviews with AI Agents and n8n Forms](web-research/conversational-interviews-with-ai-agents-and-n8n-forms/README.md) | Implements AI-powered conversational interviews using n8n Forms for interactive data collection. | n8n | Google Sheets; Redis | lint and import |
| [Convert URL HTML to Markdown Format and Get Page Links](web-research/convert-url-html-to-markdown-format-and-get-page-links/README.md) | This workflow converts HTML content from a given URL into Markdown format and extracts all page links, useful for content scraping and analysis. | n8n |  | lint and import |
| [DataForge Lite - AI URL Data Extractor](web-research/dataforge-lite-ai-url-data-extractor/README.md) | POST any URL and extract structured data using OpenAI. Returns clean JSON output for easy integration with other workflows. | n8n | OpenAI | lint and import |
| [Deduplicate Scraping AI Grants for Eligibility using AI](web-research/deduplicate-scraping-ai-grants-for-eligibility-using-ai/README.md) | Deduplicate Scraping AI Grants for Eligibility using AI. See the sticky notes in the workflow for setup. | n8n | Airtable; Gmail | lint and import |
| [Latchshot — capture a public webpage](web-research/latchshot-capture-a-public-webpage/README.md) | Captures a public URL as a binary PNG through Latchshot using an n8n Bearer credential, typed viewport inputs, bounded delay, and no embedded API... | n8n |  | lint and import |
| [Learn Anything from HN - Get Top Resource Recommendations from...](web-research/learn-anything-from-hn-get-top-resource-recommendations-from-hacker-ne/README.md) | Learn Anything from HN - Get Top Resource Recommendations from Hacker News | n8n | EmailSend; HackerNews | lint and import |
| [Live Web Research Agent with Superhighway](web-research/live-web-research-agent-with-superhighway/README.md) | Search the live web, get AI-ready results (title, URL, snippet) using Superhighway's free search API. No browser required — pure HTTP. | n8n |  | lint and import |
| [News Extraction](web-research/news-extraction/README.md) | Select only the newest news: todays date going back xy days Extracting the individual links of the press release page in order to retrieve the... | n8n | NocoDb; OpenAI | lint and import |
| [Open Deep Research - AI-Powered Autonomous Research Workflow](web-research/open-deep-research-ai-powered-autonomous-research-workflow/README.md) | SerpAPI Setup Instructions 1. Obtain your API key from https://serpapi.com/manage-api-key. | n8n | AI nodes; LmChatOpenRouter | lint and import |
| [Query Perplexity AI from your n8n workflows](web-research/query-perplexity-ai-from-your-n8n-workflows/README.md) | Query Perplexity AI from your n8n workflows. See the sticky notes in the workflow for setup. | n8n |  | lint and import |
| [RSS Keyword Alert to Telegram](web-research/rss-keyword-alert-to-telegram/README.md) | Polls RSS feeds and sends a Telegram alert only when an entry matches a keyword you choose, with duplicate-entry protection. | n8n | Telegram | lint and import |
| [Scrape and summarize webpages with AI](web-research/scrape-and-summarize-webpages-with-ai/README.md) | Scrape latest Paul Graham essays Summarize them with GPT | n8n | AI nodes; OpenAI | lint and import |
| [Vision-Based AI Agent Scraper - with Google Sheets, ScrapingBee, and...](web-research/vision-based-ai-agent-scraper-with-google-sheets-scrapingbee-and-gemin/README.md) | Vision-Based AI Agent Scraper - with Google Sheets, ScrapingBee, and Gemini. See the sticky notes in the workflow for setup. | n8n | Google Sheets | lint and import |
| [📈 Receive Daily Market News from FT.com to your Microsoft outlook...](web-research/receive-daily-market-news-from-ft-com-to-your-microsoft-outlook-inbox/README.md) | Extracts financial news from FT.com and delivers daily updates to your Outlook inbox. Automates content extraction and email delivery for timely... | n8n | MicrosoftOutlook | lint and import |
