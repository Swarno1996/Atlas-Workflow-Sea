# Personal productivity

Email, calendar, notes and messaging for one person or a small team.

40 entries. Lens: Building blocks. Back to the [map](../../README.md).

| Area | Entries |
|---|---|
| [email and calendar](#email-and-calendar) | 17 |
| [messaging and notes](#messaging-and-notes) | 13 |
| [personal and fun](#personal-and-fun) | 10 |

## Email and calendar

| Workflow | What it does | Tool | Apps | Checked |
|---|---|---|---|---|
| [AI Agent : Google calendar assistant using OpenAI](email-and-calendar/ai-agent-google-calendar-assistant-using-openai/README.md) | AI Agent : Google calendar assistant using OpenAI. See the sticky notes in the workflow for setup. | n8n | Google Calendar | lint and import |
| [AI Email Auto-Responder with Ollama](email-and-calendar/ai-email-auto-responder-with-ollama/README.md) | Classifies incoming emails, filters spam, and drafts context-aware replies using Ollama local AI. No external API keys required. | n8n | EmailReadImap | lint and import |
| [Auto Categorise Outlook Emails with AI](email-and-calendar/auto-categorise-outlook-emails-with-ai/README.md) | Automatically categorizes Outlook emails using AI models. Moves messages to folders and assigns categories based on content, reducing manual sorting. | n8n | MicrosoftOutlook | lint and import |
| [Auto-label incoming Gmail messages with AI nodes](email-and-calendar/auto-label-incoming-gmail-messages-with-ai-nodes/README.md) | Automatically labels incoming Gmail messages using AI. The workflow retrieves message content, suggests labels like Partnership or Inquiry, and... | n8n | Gmail | lint and import |
| [Basic Automatic Gmail Email Labelling with OpenAI and Gmail API](email-and-calendar/basic-automatic-gmail-email-labelling-with-openai-and-gmail-api/README.md) | Uses OpenAI and Gmail API to trigger on new emails, analyze content, and assign or create labels automatically. Helps categorize emails efficiently... | n8n | Gmail | lint and import |
| [Calendar_scheduling](email-and-calendar/calendar-scheduling/README.md) | Check if incoming email is about appointment We use LLM to check subject and body of the email and determine if it's an appointment request. | n8n | Gmail; Google Calendar | lint and import |
| [Claude AI Morning Brief](email-and-calendar/claude-ai-morning-brief/README.md) | Runs daily at 8:00 AM, compiles a personalized briefing with Claude AI, and delivers it via LINE or email. | n8n |  | lint and import |
| [Compose reply draft in Gmail with OpenAI Assistant](email-and-calendar/compose-reply-draft-in-gmail-with-openai-assistant/README.md) | Generates draft replies in Gmail using OpenAI. Triggers on new emails, extracts content, and creates a suggested reply draft to streamline responses. | n8n | Gmail | lint and import |
| [Daily AI digest of unread emails to Telegram (Italian)](email-and-calendar/daily-ai-digest-of-unread-emails-to-telegram-italian/README.md) | Sends a morning Telegram digest of unread Gmail messages, prioritized by urgency with AI. Nodes and setup notes in Italian, ideal for... | n8n | Gmail; Telegram | lint and import |
| [Daily Email Notification](email-and-calendar/daily-email-notification/README.md) | Summarizes daily inbox emails using local LLM (Ollama) and sends notifications via Telegram or ntfy. | n8n | ExecuteCommand; Telegram | lint and import |
| [Email Summary Agent](email-and-calendar/email-summary-agent/README.md) | - Starts the workflow every day at 7 AM. - Adjust the time if you want the workflow to run at a different hour. | n8n | Gmail | lint and import |
| [Gmail AI auto-responder: create draft replies to incoming emails](email-and-calendar/gmail-ai-auto-responder-create-draft-replies-to-incoming-emails/README.md) | When I receive an Email ... that Needs a Reply Generate a Reply ...as a Draft in the conversation | n8n | Gmail | lint and import |
| [InboxZero Lite - AI Email Classifier](email-and-calendar/inboxzero-lite-ai-email-classifier/README.md) | AI classifies Gmail emails as urgent, important, info, or spam using OpenAI gpt-4o-mini. Lightweight single-workflow setup with Google Sheets logging. | n8n | Gmail; Google Sheets; OpenAI | lint and import |
| [LINE Assistant with Google Calendar and Gmail](email-and-calendar/line-assistant-with-google-calendar-and-gmail/README.md) | Creates a LINE assistant that integrates with Google Calendar and Gmail. | n8n | Gmail; Google Calendar | lint and import |
| [Microsoft Outlook AI Email Assistant with contact support from...](email-and-calendar/microsoft-outlook-ai-email-assistant-with-contact-support-from-monday/README.md) | An AI-powered assistant for Outlook that processes emails, sanitizes content, and assigns categories using rules from Airtable. Integrates with... | n8n | Airtable; MicrosoftOutlook; MondayCom | lint and import |
| [Send a ChatGPT email reply and save responses to Google Sheets](email-and-calendar/send-a-chatgpt-email-reply-and-save-responses-to-google-sheets/README.md) | Configuration If you decide to use your own spreadsheet, it is up to you to ensure all columns are present before running this workflow. | n8n | Gmail; Google Sheets; OpenAI | lint and import |
| [Send specific PDF attachments from Gmail to Google Drive using OpenAI](email-and-calendar/send-specific-pdf-attachments-from-gmail-to-google-drive-using-openai/README.md) | Send specific PDF attachments from Gmail to Google Drive using OpenAI DISCLAIMER: You may have varying success when using this workflow so be... | n8n | Gmail; Google Drive; OpenAI; ReadPDF | lint and import |

## Messaging and notes

| Workflow | What it does | Tool | Apps | Checked |
|---|---|---|---|---|
| [AI: Summarize podcast episode and enhance using Wikipedia](messaging-and-notes/ai-summarize-podcast-episode-and-enhance-using-wikipedia/README.md) | Summarizes podcast episodes and enhances the summary with information from Wikipedia using AI. | n8n | Gmail | lint and import |
| [Angie, Personal AI Assistant with Telegram Voice and Text](messaging-and-notes/angie-personal-ai-assistant-with-telegram-voice-and-text/README.md) | Personal voice & text assistant bot that answers queries, manages tasks, and interacts naturally using AI. | n8n | Baserow; Gmail; Google Calendar; Telegram | lint and import |
| [Chat with your event schedule from Google Sheets in Telegram](messaging-and-notes/chat-with-your-event-schedule-from-google-sheets-in-telegram/README.md) | Connects a Google Sheet containing an event schedule to Telegram, allowing users to query their schedule through a Telegram bot. | n8n | Google Sheets; Telegram | lint and import |
| [Daily Podcast Summary](messaging-and-notes/daily-podcast-summary/README.md) | Daily Podcast Summary This workflow will summarize the content in the day's top podcasts for a certain genre, then send you the podcasts with... | n8n | Gmail; OpenAI | lint and import |
| [Glasp Highlights Auto Export](messaging-and-notes/glasp-highlights-auto-export/README.md) | Fetches new Glasp highlights on a schedule and formats them for export to any destination (Notion, Slack, Google Sheets, etc.). | n8n |  | lint and import |
| [Obsidian Notes Read Aloud](messaging-and-notes/obsidian-notes-read-aloud/README.md) | Converts Obsidian notes into audio format as a podcast feed. | n8n | Google Sheets | lint and import |
| [Siri AI Agent with Apple Shortcuts](messaging-and-notes/siri-ai-agent-with-apple-shortcuts/README.md) | Creates a Siri-powered AI agent using Apple Shortcuts. | n8n | AI nodes; OpenAI | lint and import |
| [Summarize the New Documents from Google Drive and Save Summary in...](messaging-and-notes/summarize-the-new-documents-from-google-drive-and-save-summary-in-goog/README.md) | Monitors Google Drive for new documents, summarizes their content using AI, and saves these summaries into a Google Sheet for quick overview and... | n8n | Google Drive; Google Sheets; GoogleDocs | lint and import |
| [Summarize YouTube Videos from Transcript](messaging-and-notes/summarize-youtube-videos-from-transcript/README.md) | Summarize YouTube videos This project automates the summarization of YouTube videos, transforming lengthy content into concise, actionable insights. | n8n | AI nodes; OpenAI | lint and import |
| [Text automations using Apple Shortcuts](messaging-and-notes/text-automations-using-apple-shortcuts/README.md) | Implements text-based automations with Apple Shortcuts. | n8n | AI nodes | lint and import |
| [Translate Telegram audio messages with AI (55 supported languages)](messaging-and-notes/translate-telegram-audio-messages-with-ai-55-supported-languages/README.md) | Receives voice messages, transcribes them, and sends back translations in over 50 languages. | n8n | Telegram | lint and import |
| [Use AI to organize your Todoist Inbox](messaging-and-notes/use-ai-to-organize-your-todoist-inbox/README.md) | Automatically organizes tasks in Todoist using AI. | n8n | Todoist | lint and import |
| [YouTube Transcript to Executive Summary (Free)](messaging-and-notes/youtube-transcript-to-executive-summary-free/README.md) | Fetches a YouTube video transcript and generates a clean 3-5 paragraph executive summary using OpenAI GPT-4o-mini. Webhook-triggered, returns JSON... | n8n | OpenAI | lint and import |

## Personal and fun

| Workflow | What it does | Tool | Apps | Checked |
|---|---|---|---|---|
| [AI-Powered Children's Arabic Storytelling on Telegram](personal-and-fun/ai-powered-children-s-arabic-storytelling-on-telegram/README.md) | A Telegram bot that uses OpenAI to generate and narrate children's stories in Arabic, making storytelling interactive and educational for young users. | n8n | Telegram | lint and import |
| [AI-Powered Children's English Storytelling on Telegram with OpenAI](personal-and-fun/ai-powered-children-s-english-storytelling-on-telegram-with-openai/README.md) | Creates and tells children's stories in English using OpenAI to engage young audiences in an interactive way. | n8n | Telegram | lint and import |
| [Bitcoin price alert to Telegram with CoinPaprika](personal-and-fun/bitcoin-price-alert-to-telegram-with-coinpaprika/README.md) | Polls the keyless CoinPaprika API on a schedule and sends a Telegram alert when Bitcoin moves 5% or more in 24h. No API key or signup required; swap... | n8n | Telegram | lint and import |
| [Hacker News Throwback Machine](personal-and-fun/hacker-news-throwback-machine/README.md) | Shows what was popular on Hacker News on this day in previous years. | n8n | Telegram | lint and import |
| [Monthly Spotify Track Archiving](personal-and-fun/monthly-spotify-track-archiving/README.md) | Archives and classifies monthly Spotify tracks into playlists. | n8n | Google Sheets; Spotify | lint and import |
| [Organise Your Local File Directories With AI](personal-and-fun/organise-your-local-file-directories-with-ai/README.md) | Organise Your Local File Directories With AI. See the sticky notes in the workflow for setup. | n8n | ExecuteCommand; LocalFile | lint and import |
| [Post New Live Tennis Matches to Discord on a Schedule](personal-and-fun/post-new-live-tennis-matches-to-discord-on-a-schedule/README.md) | Every 5 minutes, fetches the currently live tennis matches from the Live Tennis API, keeps only the ones newly in progress (deduplicated across... | n8n | Discord | lint and import |
| [Send daily translated Calvin and Hobbes Comics to Discord](personal-and-fun/send-daily-translated-calvin-and-hobbes-comics-to-discord/README.md) | This workflow automates the daily retrieval of Calvin and Hobbes comics, translates the dialogues into English and Korean (or other languages), and... | n8n | Discord | lint and import |
| [Telegram to Spotify with OpenAI](personal-and-fun/telegram-to-spotify-with-openai/README.md) | Lets users request songs or playlists in Telegram and automatically create them in Spotify via OpenAI. | n8n | Spotify; Telegram | lint and import |
| [Transform Image to Lego Style Using Line and Dall-E](personal-and-fun/transform-image-to-lego-style-using-line-and-dall-e/README.md) | Transform Image to Lego Style Using Line and Dall-E | n8n | AI nodes | lint and import |
