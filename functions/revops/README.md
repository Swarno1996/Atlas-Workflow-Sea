# Revenue operations and data

CRM hygiene, reporting, analytics and data movement for revenue teams.

18 entries. Lens: GTM. Back to the [map](../../README.md).

| Area | Entries |
|---|---|
| [data and sync](#data-and-sync) | 10 |
| [reliability](#reliability) | 3 |
| [reporting and analytics](#reporting-and-analytics) | 5 |

## Data and sync

| Workflow | What it does | Tool | Apps | Checked |
|---|---|---|---|---|
| [AI Agent to chat with Airtable and analyze data](data-and-sync/ai-agent-to-chat-with-airtable-and-analyze-data/README.md) | This workflow creates an AI agent that can chat with Airtable, analyze data, and perform queries based on user requests. It can handle aggregation... | n8n | Airtable | lint and import |
| [AI Agent to chat with Supabase_PostgreSQL DB](data-and-sync/ai-agent-to-chat-with-supabase-postgresql-db/README.md) | AI Agent to chat with Supabase_PostgreSQL DB. See the sticky notes in the workflow for setup. | n8n | Postgres | lint and import |
| [Airtable to Google Sheets Auto-Sync](data-and-sync/airtable-to-google-sheets-auto-sync/README.md) | Automates bidirectional sync between Airtable and Google Sheets using n8n. Searches Airtable for recently updated records and upserts them into... | n8n | Airtable; Google Sheets | lint and import |
| [Chat with a Google Sheet using AI](data-and-sync/chat-with-a-google-sheet-using-ai/README.md) | Allows users to interact with and query data within a Google Sheet using natural language via an AI model, making data analysis more accessible. | n8n | Google Sheets | lint and import |
| [Chat with Postgresql Database](data-and-sync/chat-with-postgresql-database/README.md) | This workflow enables an AI assistant to chat with a PostgreSQL database, allowing users to query and retrieve data using natural language. It... | n8n | Postgres | lint and import |
| [Generate SQL queries from schema only - AI-powered](data-and-sync/generate-sql-queries-from-schema-only-ai-powered/README.md) | This workflow uses AI to generate SQL queries based on a given database schema, making it easier to interact with databases without manual query... | n8n | MySql; ReadWriteFile | lint and import |
| [Get Airtable data via AI and Obsidian Notes](data-and-sync/get-airtable-data-via-ai-and-obsidian-notes/README.md) | This workflow retrieves data from Airtable using an AI agent and integrates it with Obsidian Notes, allowing for seamless data access and... | n8n | Airtable | lint and import |
| [Prepare CSV files with GPT-4](data-and-sync/prepare-csv-files-with-gpt-4/README.md) | This is a helper workflow to create 3 CSV files Feel free to adapt as needed Some mock data from GPT is pinned for convenience These 2 nodes fix an... | n8n | OpenAI; SpreadsheetFile | lint and import |
| [Remove Personally Identifiable Information (PII) from CSV Files with...](data-and-sync/remove-personally-identifiable-information-pii-from-csv-files-with-ope/README.md) | Remove PII from CSV Files This workflow monitors a Google Drive folder for new CSV files, identifies and removes PII columns using OpenAI, and... | n8n | Google Drive | lint and import |
| [Talk to your SQLite database with a LangChain AI Agent](data-and-sync/talk-to-your-sqlite-database-with-a-langchain-ai-agent/README.md) | This workflow allows users to interact with a SQLite database using a LangChain AI agent, enabling natural language queries and data retrieval from... | n8n | Compression; ReadWriteFile | lint and import |

## Reliability

| Workflow | What it does | Tool | Apps | Checked |
|---|---|---|---|---|
| [GTM 04: Error alerts](reliability/gtm-04-error-alerts/README.md) | GTM 04: Error alerts | n8n | Gmail | engine tested, import |
| [GTM-00 Error alerts](reliability/gtm-00-error-alerts/README.md) | Every GTM flow points its error workflow here. One readable Slack alert per failed execution. | n8n | Slack | unit and import |
| [GTM-00b Silent workflow watch](reliability/gtm-00b-silent-workflow-watch/README.md) | Finds active flows that stopped running without failing. Missing runs never reach an error workflow, so this checks them daily. | n8n | Slack | unit and import |

## Reporting and analytics

| Workflow | What it does | Tool | Apps | Checked |
|---|---|---|---|---|
| [GTM 03: Daily funnel digest](reporting-and-analytics/gtm-03-daily-funnel-digest/README.md) | GTM 03: Daily funnel digest | n8n | Gmail | engine tested, e2e |
| [GTM L1: Weekly prospecting run with summary](reporting-and-analytics/gtm-l1-weekly-prospecting-run-with-summary/README.md) | GTM L1: Weekly prospecting run with summary | langdock | Langdock; gtm-prospecting-engine | spec |
| [GTM-11 Daily funnel digest](reporting-and-analytics/gtm-11-daily-funnel-digest/README.md) | Every weekday morning: new contacts, new deals and meetings in the last 24 hours. Zero or below minimum is an ALERT, which catches the failures that... | n8n | Slack | unit and import |
| [Visualize SQL Agent queries with OpenAI and Quickchart.io](reporting-and-analytics/visualize-sql-agent-queries-with-openai-and-quickchart-io/README.md) | Creates visualizations from SQL queries using OpenAI and Quickchart.io. | n8n | AI nodes; OpenAI | lint and import |
| [🤖🧑‍💻 AI Agent for Top n8n Creators Leaderboard Reporting](reporting-and-analytics/ai-agent-for-top-n8n-creators-leaderboard-reporting/README.md) | AI Agent for n8n Creator Leaderboard Stats https://github.com/teds-tech-talks/n8n-community-leaderboard Tool Call for n8n Creators Stats... | n8n | Gmail; Google Drive; ReadWriteFile; Telegram | lint and import |
