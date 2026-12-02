# Sales

Finding, qualifying, contacting and closing customers.

37 entries. Lens: GTM. Back to the [map](../../README.md).

| Area | Entries |
|---|---|
| [crm](#crm) | 1 |
| [ecommerce](#ecommerce) | 2 |
| [inbound and qualification](#inbound-and-qualification) | 7 |
| [meetings and calls](#meetings-and-calls) | 10 |
| [outreach and replies](#outreach-and-replies) | 7 |
| [proposals and rfps](#proposals-and-rfps) | 1 |
| [prospecting and enrichment](#prospecting-and-enrichment) | 8 |
| [scoring and targeting](#scoring-and-targeting) | 1 |

## Crm

| Workflow | What it does | Tool | Apps | Checked |
|---|---|---|---|---|
| [GTM-04 CRM guard (HubSpot)](crm/gtm-04-crm-guard-hubspot/README.md) | Sub-workflow. The only place that writes companies and contacts. Suppression first, then lookup by domain and email, then create or update, never... | n8n | DataTable | unit and e2e |

## Ecommerce

| Workflow | What it does | Tool | Apps | Checked |
|---|---|---|---|---|
| [OpenAI Personal Shopper with RAG and WooCommerce](ecommerce/openai-personal-shopper-with-rag-and-woocommerce/README.md) | OpenAI Personal Shopper with RAG and WooCommerce. See the sticky notes in the workflow for setup. | n8n | Google Drive; WooCommerce | lint and import |
| [Optimize & Update Printify Title and Description](ecommerce/optimize-update-printify-title-and-description/README.md) | Automates optimization of Printify product titles and descriptions. | n8n | Google Sheets | lint and import |

## Inbound and qualification

| Workflow | What it does | Tool | Apps | Checked |
|---|---|---|---|---|
| [B2B Demo Lead Rescue Desk - Enrich, Score, Route, and Escalate](inbound-and-qualification/b2b-demo-lead-rescue-desk-enrich-score-route-and-escalate/README.md) | Receives website leads by webhook, validates contact data, enriches page context, scores and routes each lead, logs the audit trail in Google... | n8n | Gmail; Google Sheets | lint and import |
| [Capture WhatsApp Leads to Google Sheets with Instant Hebrew Auto-Reply](inbound-and-qualification/capture-whatsapp-leads-to-google-sheets-with-instant-hebrew-auto-reply/README.md) | Capture WhatsApp leads into Google Sheets Every incoming WhatsApp message becomes a lead row in Google Sheets, and the sender instantly gets a... | n8n | Google Sheets | lint and import |
| [GTM-05 Inbound speed to lead](inbound-and-qualification/gtm-05-inbound-speed-to-lead/README.md) | Website and form leads: guard the payload, answer the caller at once, dedupe, write the CRM through GTM-04, tier, and put a task with an SLA in... | n8n | DataTable; Slack | unit and import |
| [Qualify new leads in Google Sheets via OpenAI's GPT-4](inbound-and-qualification/qualify-new-leads-in-google-sheets-via-openai-s-gpt-4/README.md) | Uses OpenAI's GPT-4 to analyze and qualify new leads entered into a Google Sheet, helping sales teams prioritize their outreach. | n8n | Google Sheets; OpenAI | lint and import |
| [Qualify WhatsApp leads with an AI agent on the Meta Cloud API with...](inbound-and-qualification/qualify-whatsapp-leads-with-an-ai-agent-on-the-meta-cloud-api-with-han/README.md) | Qualify WhatsApp leads with an AI agent on the Meta Cloud API with handoff and follow-ups Who it is for. | n8n |  | lint and import |
| [Score inbound leads with AI, reply by SMS or WhatsApp, book calendar...](inbound-and-qualification/score-inbound-leads-with-ai-reply-by-sms-or-whatsapp-book-calendar-slo/README.md) | Normalises leads from web forms, ad platforms and CRM webhooks with a 24 hour duplicate guard, scores them with AI, gives hot leads an instant SMS... | n8n |  | lint and import |
| [Website leads to Google Sheets with Telegram alert and auto-reply...](inbound-and-qualification/website-leads-to-google-sheets-with-telegram-alert-and-auto-reply-ital/README.md) | Captures website form leads via webhook, appends them to Google Sheets, alerts the owner on Telegram and sends a courtesy reply to the lead. Docs in... | n8n | Gmail; Google Sheets; Telegram | lint and import |

## Meetings and calls

| Workflow | What it does | Tool | Apps | Checked |
|---|---|---|---|---|
| [Automate Sales Meeting Prep with AI & APIFY Sent To WhatsApp](meetings-and-calls/automate-sales-meeting-prep-with-ai-apify-sent-to-whatsapp/README.md) | Automate Sales Meeting Prep with AI & APIFY Sent To WhatsApp. See the sticky notes in the workflow for setup. | n8n | Gmail; Google Calendar; WhatsApp | lint and import |
| [GTM 02: Dialfire call outcome to CRM](meetings-and-calls/gtm-02-dialfire-call-outcome-to-crm/README.md) | GTM 02: Dialfire call outcome to CRM | n8n |  | engine tested, e2e |
| [GTM L2: Call prep on demand](meetings-and-calls/gtm-l2-call-prep-on-demand/README.md) | GTM L2: Call prep on demand | langdock | Langdock; gtm-prospecting-engine | spec |
| [GTM L3: Call notes triage to CRM](meetings-and-calls/gtm-l3-call-notes-triage-to-crm/README.md) | GTM L3: Call notes triage to CRM | langdock | Langdock; gtm-prospecting-engine | spec |
| [GTM-08 Call outcome write-back](meetings-and-calls/gtm-08-call-outcome-write-back/README.md) | Dialer webhook to CRM. A contract guard throws on unknown statuses, repeated call ids are ignored, and every CRM write is planned in code and... | n8n | DataTable; Slack | unit and e2e |
| [GTM-10 Meeting prep brief](meetings-and-calls/gtm-10-meeting-prep-brief/README.md) | Thirty to ninety minutes before an external meeting, the rep gets a short brief built from CRM facts. The model writes only from the facts it is... | n8n | Google Calendar; Slack | unit and import |
| [Handling Appointment Leads with Twilio, Cal.com and AI](meetings-and-calls/handling-appointment-leads-with-twilio-cal-com-and-ai/README.md) | Manages appointment scheduling and follow-ups using Twilio and Cal.com. | n8n | Airtable; Twilio | lint and import |
| [Qualifying Appointment Requests with AI & n8n Forms](meetings-and-calls/qualifying-appointment-requests-with-ai-n8n-forms/README.md) | Uses AI to qualify and process appointment requests submitted through n8n Forms. | n8n | Gmail; Google Calendar | lint and import |
| [VoiceAgent Lite - Phone Call Logger](meetings-and-calls/voiceagent-lite-phone-call-logger/README.md) | Logs phone calls from Vapi.ai or Bland.ai to Google Sheets via webhook. Captures caller info, duration, and transcript summary. | n8n | Google Sheets | lint and import |
| [Zoom AI Meeting Assistant](meetings-and-calls/zoom-ai-meeting-assistant/README.md) | Creates meeting summaries, ClickUp tasks, and schedules follow-ups from Zoom meetings. | n8n | ClickUp; EmailSend; MicrosoftOutlook; Zoom | lint and import |

## Outreach and replies

| Workflow | What it does | Tool | Apps | Checked |
|---|---|---|---|---|
| [Automate LinkedIn Outreach with Notion and OpenAI](outreach-and-replies/automate-linkedin-outreach-with-notion-and-openai/README.md) | Automates LinkedIn outreach by fetching daily posts from a Notion database, formatting them with OpenAI for LinkedIn engagement, and then posting... | n8n | LinkedIn; Notion | lint and import |
| [Classify lemlist replies using OpenAI and automate reply handling](outreach-and-replies/classify-lemlist-replies-using-openai-and-automate-reply-handling/README.md) | Classify lemlist replies using OpenAI and automate reply handling. See the sticky notes in the workflow for setup. | n8n | Lemlist; Slack | lint and import |
| [GTM-06 Outbound sequence engine](outreach-and-replies/gtm-06-outbound-sequence-engine/README.md) | Sends the next due step for every active contact. State lives in a data table, so replies, unsubscribes and suppressions stop the next send. No... | n8n | DataTable; Gmail | unit and import |
| [GTM-07 Reply triage](outreach-and-replies/gtm-07-reply-triage/README.md) | Classifies replies to outbound, then stops, snoozes, suppresses or hands off. Auto replies are caught from headers before any model call; low... | n8n | DataTable; Gmail; Slack | unit and import |
| [LeadPilot Lite - AI Cold Email Writer](outreach-and-replies/leadpilot-lite-ai-cold-email-writer/README.md) | AI writes personalized cold emails from a Google Sheets lead list using OpenAI. Generates subject lines and body text tailored to each prospect. | n8n | Google Sheets; OpenAI | lint and import |
| [Qualify replies from Pipedrive persons with AI](outreach-and-replies/qualify-replies-from-pipedrive-persons-with-ai/README.md) | Uses AI to qualify and categorize replies from Pipedrive contacts. | n8n | Gmail; OpenAI; Pipedrive | lint and import |
| [Website-Grounded Cold Email Writer](outreach-and-replies/website-grounded-cold-email-writer/README.md) | Fetches each lead's real website, extracts the page text, and writes a personalized cold email grounded only in that content. Flags thin or broken... | n8n | AI nodes; OpenAI | lint and import |

## Proposals and rfps

| Workflow | What it does | Tool | Apps | Checked |
|---|---|---|---|---|
| [Automate Your RFP Process with OpenAI Assistants](proposals-and-rfps/automate-your-rfp-process-with-openai-assistants/README.md) | Automate Your RFP Process with OpenAI Assistants. See the sticky notes in the workflow for setup. | n8n | Gmail; GoogleDocs; Slack | lint and import |

## Prospecting and enrichment

| Workflow | What it does | Tool | Apps | Checked |
|---|---|---|---|---|
| [Check a company in seven EU business registers from a form](prospecting-and-enrichment/check-a-company-in-seven-eu-business-registers-from-a-form/README.md) | Somebody submits a company name or registration number through an n8n Form and the workflow reads the official business register of Czechia,... | n8n | Apify | lint and import |
| [Create, update, and get a profile in Humantic AI](prospecting-and-enrichment/create-update-and-get-a-profile-in-humantic-ai/README.md) | Manages user profiles in Humantic AI platform. | n8n | HumanticAi | lint and import |
| [Enrich a Google Sheet of companies with EU business register data](prospecting-and-enrichment/enrich-a-google-sheet-of-companies-with-eu-business-register-data/README.md) | Takes a column of company names from a Google Sheet, looks each one up in the official register of seven European countries, and writes the... | n8n | Apify; Google Sheets | lint and import |
| [Enrich Pipedrive's Organization Data with OpenAI GPT-4o & Notify it...](prospecting-and-enrichment/enrich-pipedrive-s-organization-data-with-openai-gpt-4o-notify-it-in-s/README.md) | Enriches Pipedrive organization data by scraping website content, using OpenAI GPT-4o to generate a summary, and adding it as a note in Pipedrive,... | n8n | Pipedrive; Slack | lint and import |
| [Extract source-backed company website metadata with Apify](prospecting-and-enrichment/extract-source-backed-company-website-metadata-with-apify/README.md) | Validates one company domain, runs a cost-capped Apify Actor, and accepts exactly one website-metadata candidate result with provenance for human... | n8n |  | lint and import |
| [GTM](https://github.com/kevorklepedjian1/N8N-GTM) (linked) |  | n8n |  | linked only |
| [GTM 01: Scheduled prospecting run](prospecting-and-enrichment/gtm-01-scheduled-prospecting-run/README.md) | GTM 01: Scheduled prospecting run | n8n | Gmail | engine tested, e2e |
| [GTM-03 Enrichment waterfall](prospecting-and-enrichment/gtm-03-enrichment-waterfall/README.md) | Sub-workflow. Asks providers in order and stops at the first verified result. No provider answer means no email: addresses are never guessed. | n8n |  | unit and e2e |

## Scoring and targeting

| Workflow | What it does | Tool | Apps | Checked |
|---|---|---|---|---|
| [GTM-02 Score accounts](scoring-and-targeting/gtm-02-score-accounts/README.md) | Sub-workflow. Ranks accounts by ICP fit plus signals that lose half their weight every 45 days. Fit alone cannot reach tier A. | n8n |  | unit and e2e |
