# Operations, HR and finance

Internal operations, people, finance, documents and admin.

43 entries. Lens: Company. Back to the [map](../../README.md).

| Area | Entries |
|---|---|
| [documents](#documents) | 11 |
| [finance](#finance) | 13 |
| [hr and recruiting](#hr-and-recruiting) | 12 |
| [internal ops](#internal-ops) | 5 |
| [orders and fulfilment](#orders-and-fulfilment) | 2 |

## Documents

| Workflow | What it does | Tool | Apps | Checked |
|---|---|---|---|---|
| [AI Data Extraction with Dynamic Prompts and Airtable](documents/ai-data-extraction-with-dynamic-prompts-and-airtable/README.md) | AI-driven data extraction with Airtable integration. | n8n | Airtable | lint and import |
| [AI Data Extraction with Dynamic Prompts and Baserow](documents/ai-data-extraction-with-dynamic-prompts-and-baserow/README.md) | AI-driven data extraction with Baserow integration. | n8n | AI nodes; OpenAI | lint and import |
| [Convert Markdown into a branded PDF with a table of contents using...](documents/convert-markdown-into-a-branded-pdf-with-a-table-of-contents-using-pdf/README.md) | Receives Markdown over a webhook, numbers the headings, builds a table of contents from those same numbers, skips headings inside fenced code... | n8n | PdfMint | lint and import |
| [Deterministic Exact-Match Quote Guard for AI and OCR Inputs](documents/deterministic-exact-match-quote-guard-for-ai-and-ocr-inputs/README.md) | Validates untrusted extracted line items, accepts only exact synthetic catalog references, ignores claimed prices, and returns HTTP 422 with... | n8n |  | lint and import |
| [Extract and process information directly from PDF using Claude and...](documents/extract-and-process-information-directly-from-pdf-using-claude-and-gem/README.md) | This workflow extracts and processes information directly from PDFs using advanced AI models like Claude and Gemini, enabling intelligent document... | n8n | Google Drive | lint and import |
| [Extract data from PDFs with human-in-the-loop validation and...](documents/extract-data-from-pdfs-with-human-in-the-loop-validation-and-auto-trai/README.md) | Extracts structured data from invoices and similar documents using Cradl AI. Flags low-confidence predictions for human review before they enter... | n8n | CradlAi; Gmail; Google Sheets | lint and import |
| [Extract personal data with a self-hosted LLM Mistral NeMo](documents/extract-personal-data-with-a-self-hosted-llm-mistral-nemo/README.md) | Update data source When you change the data source, remember to update the Prompt Source (User Message) setting in the Basic LLM Chain node. | n8n | AI nodes; LmChatOllama | lint and import |
| [Extract text from PDF and image using Vertex AI (Gemini) into CSV](documents/extract-text-from-pdf-and-image-using-vertex-ai-gemini-into-csv/README.md) | This workflow extracts text from PDFs and images using Vertex AI (Gemini), routes based on file type, and converts the extracted data into a CSV... | n8n | Google Drive | lint and import |
| [Fill PDF with JustFill](documents/fill-pdf-with-justfill/README.md) | Fills an existing PDF from JSON using reviewed field names, rejecting unknown or ambiguous mappings before filling. Requires a JustFill API key and... | n8n |  | lint and import |
| [Issue a Verifiable Certificate (Attestify API)](documents/issue-a-verifiable-certificate-attestify-api/README.md) | POST recipient and course data to a free API and receive a permanent, tamper-evident public verify page (Ed25519-signed — change one character and... | n8n |  | lint and import |
| [Manipulate PDF with Adobe developer API](documents/manipulate-pdf-with-adobe-developer-api/README.md) | Adobe API Wrapper See Adobe documentation: - https://developer.adobe.com/document-services/docs/overview/pdf-services-api/howtos/ -... | n8n | Dropbox | lint and import |

## Finance

| Workflow | What it does | Tool | Apps | Checked |
|---|---|---|---|---|
| [AI agent: expense tracker in Google Sheets and n8n chat](finance/ai-agent-expense-tracker-in-google-sheets-and-n8n-chat/README.md) | Save your expenses via chat message. LLM will parse your message to structured JSON and save as a new row into Google Sheet. | n8n | Google Sheets | lint and import |
| [Automatic payment reminders from Google Sheets (Italian)](finance/automatic-payment-reminders-from-google-sheets-italian/README.md) | Checks an invoices sheet every weekday morning and emails polite payment reminders for invoices due within 3 days or overdue. Docs in Italian. | n8n | Gmail; Google Sheets | lint and import |
| [Build a Financial Documents Assistant using Qdrant and Mistral.ai](finance/build-a-financial-documents-assistant-using-qdrant-and-mistral-ai/README.md) | Build a Financial Documents Assistant using Qdrant and Mistral.ai. See the sticky notes in the workflow for setup. | n8n | LocalFile; ReadWriteFile | lint and import |
| [Create and send Pennylane invoices from webhook data](finance/create-and-send-pennylane-invoices-from-webhook-data/README.md) | Receives validated invoice data through an HTTP Basic Auth-protected webhook, finds or creates the customer in Pennylane, creates a finalized... | n8n |  | lint and import |
| [Extract spend details (template)](finance/extract-spend-details-template/README.md) | A. Get data - Set up labels in Gmail - Suggested using Gmail filters to move emails to labels automatically B. | n8n | Gmail; Google Sheets | lint and import |
| [Extract, validate and post supplier invoices with AI and route...](finance/extract-validate-and-post-supplier-invoices-with-ai-and-route-exceptio/README.md) | Extracts supplier, TRN, invoice number, date, totals and lines from the invoice, validates them against the supplier master and open purchase orders... | n8n |  | lint and import |
| [Inbox Rail Audit - Gmail payment rails to Google Sheets](finance/inbox-rail-audit-gmail-payment-rails-to-google-sheets/README.md) | One pass over ~13 months of Gmail receipt metadata. Groups charges by payment rail (PayPal, Apple/Apple Pay, Google Play/Pay, Stripe/Paddle,... | n8n | Gmail; Google Sheets | lint and import |
| [Invoice data extraction with LlamaParse and OpenAI](finance/invoice-data-extraction-with-llamaparse-and-openai/README.md) | This workflow extracts structured data from invoices using LlamaParse and OpenAI, then processes it with a structured output parser for detailed... | n8n | Gmail; Google Sheets | lint and import |
| [Reconcile Rent Payments with Local Excel Spreadsheet and OpenAI](finance/reconcile-rent-payments-with-local-excel-spreadsheet-and-openai/README.md) | Reconcile Rent Payments with Local Excel Spreadsheet and OpenAI. See the sticky notes in the workflow for setup. | n8n | LocalFile; ReadWriteFile | lint and import |
| [Route spend requests to approvers by threshold with deputies,...](finance/route-spend-requests-to-approvers-by-threshold-with-deputies-reminders/README.md) | Picks the approval tier by request type and amount, routes to the named deputy when the approver is out of office, never lets a requester approve... | n8n |  | lint and import |
| [Run month end close checks and send a management pack with AI...](finance/run-month-end-close-checks-and-send-a-management-pack-with-ai-commenta/README.md) | Pulls this month's and last month's trial balance, runs seven close checks against a materiality figure, builds the P&L against last month, drafts... | n8n |  | lint and import |
| [Send Escalating WhatsApp Invoice Reminders from Google Sheets (Hebrew)](finance/send-escalating-whatsapp-invoice-reminders-from-google-sheets-hebrew/README.md) | Send Escalating WhatsApp Invoice Reminders from Google Sheets (Hebrew) How it works This workflow runs every morning at 09:00 to check a Google... | n8n | Google Sheets | lint and import |
| [Transcribing Bank Statements To Markdown Using Gemini Vision AI](finance/transcribing-bank-statements-to-markdown-using-gemini-vision-ai/README.md) | Try Me Out! This workflow converts a bank statement to markdown, faithfully capturing the details using the power of Vision Language Models ("VLMs"). | n8n | Compression; Google Drive | lint and import |

## Hr and recruiting

| Workflow | What it does | Tool | Apps | Checked |
|---|---|---|---|---|
| [BambooHR AI-Powered Company Policies and Benefits Chatbot](hr-and-recruiting/bamboohr-ai-powered-company-policies-and-benefits-chatbot/README.md) | BambooHR AI-Powered Company Policies and Benefits Chatbot. See the sticky notes in the workflow for setup. | n8n | BambooHr | lint and import |
| [CV Resume PDF Parsing with Multimodal Vision AI](hr-and-recruiting/cv-resume-pdf-parsing-with-multimodal-vision-ai/README.md) | This workflow converts candidate resume PDFs to images, uses a Vision Language Model to assess candidate fit, and includes logic to bypass hidden AI... | n8n | Google Drive | lint and import |
| [CV Screening with OpenAI](hr-and-recruiting/cv-screening-with-openai/README.md) | CV Screening with OpenAI. See the sticky notes in the workflow for setup. | n8n |  | lint and import |
| [Extract data from resume and create PDF with Gotenberg](hr-and-recruiting/extract-data-from-resume-and-create-pdf-with-gotenberg/README.md) | This workflow extracts structured data from resumes using AI, converts it into HTML, and then generates a well-formatted PDF using Gotenberg. | n8n | Telegram | lint and import |
| [Handling Job Application Submissions with AI and n8n Forms](hr-and-recruiting/handling-job-application-submissions-with-ai-and-n8n-forms/README.md) | This workflow automates the handling of job application submissions by extracting information from resumes (PDFs) using AI, parsing it into a... | n8n | Airtable | lint and import |
| [HR & IT Helpdesk Chatbot with Audio Transcription](hr-and-recruiting/hr-it-helpdesk-chatbot-with-audio-transcription/README.md) | HR & IT Helpdesk Chatbot with Audio Transcription. See the sticky notes in the workflow for setup. | n8n | Telegram | lint and import |
| [HR Job Posting and Evaluation with AI](hr-and-recruiting/hr-job-posting-and-evaluation-with-ai/README.md) | Grab User Details and Update in Airtable Download the CV and get the job description and requirements. | n8n | Airtable; EmailSend; Google Calendar; Google Drive | lint and import |
| [HR-focused automation pipeline with AI](hr-and-recruiting/hr-focused-automation-pipeline-with-ai/README.md) | HR Expert This workflow automates the process of handling job applications by extracting relevant information from submitted CVs, analyzing the... | n8n | Google Drive; Google Sheets | lint and import |
| [Internship Informer](hr-and-recruiting/internship-informer/README.md) | Extracts and parses internship postings from Telegram channels using AI, scrapes application pages via Firecrawl, filters for eligibility, and sends... | n8n | DataTable; Google Calendar; Google Sheets; HttpRequest;... | lint and import |
| [Resume Bot](hr-and-recruiting/resume-bot/README.md) | An AI-powered resume and cover letter assistant on Telegram that parses PDF resumes, updates user profiles in Supabase, and compiles tailored LaTeX... | n8n | Ssh; Supabase; Telegram | lint and import |
| [Screen Applicants With AI, notify HR and save them in a Google Sheet](hr-and-recruiting/screen-applicants-with-ai-notify-hr-and-save-them-in-a-google-sheet/README.md) | Automates the screening of job applicants using AI, notifies HR of qualified candidates, and saves applicant data into a Google Sheet. | n8n | Gmail; Google Sheets | lint and import |
| [Spot Workplace Discrimination Patterns with AI](hr-and-recruiting/spot-workplace-discrimination-patterns-with-ai/README.md) | Spot Workplace Discrimination Patterns using ScrapingBee, Glassdoor, OpenAI, and QuickChart Use ScrapingBee to gather raw data from Glassdoor Due to... | n8n | QuickChart | lint and import |

## Internal ops

| Workflow | What it does | Tool | Apps | Checked |
|---|---|---|---|---|
| [Actioning Your Meeting Next Steps using Transcripts and AI](internal-ops/actioning-your-meeting-next-steps-using-transcripts-and-ai/README.md) | Actioning Your Meeting Next Steps using Transcripts and AI. See the sticky notes in the workflow for setup. | n8n | Google Calendar; Google Drive | lint and import |
| [AI Agent for project management and meetings with Airtable and...](internal-ops/ai-agent-for-project-management-and-meetings-with-airtable-and-firefli/README.md) | This workflow uses an AI agent to automate project management tasks and meeting follow-ups by analyzing call transcripts from Fireflies. It creates... | n8n | Airtable; Gmail; Google Calendar | lint and import |
| [Daily meetings summarization with Gemini AI](internal-ops/daily-meetings-summarization-with-gemini-ai/README.md) | Gemini Flash model a base Send the response from AI back to slack channel Trigger the task daily, receive the meetings data, process the data and... | n8n | Google Calendar; Slack | lint and import |
| [Enrich Property Inventory Survey with Image Recognition and AI Agent](internal-ops/enrich-property-inventory-survey-with-image-recognition-and-ai-agent/README.md) | Enrich Property Inventory Survey with Image Recognition and AI Agent. See the sticky notes in the workflow for setup. | n8n | Airtable | lint and import |
| [Turn Emails into AI-Enhanced Tasks in Notion (Multi-User Support)...](internal-ops/turn-emails-into-ai-enhanced-tasks-in-notion-multi-user-support-with-g/README.md) | Transforms emails into AI-enhanced tasks in Notion, supporting multiple users. It integrates with Gmail for email triggers, Airtable for routing,... | n8n | Airtable; Gmail | lint and import |

## Orders and fulfilment

| Workflow | What it does | Tool | Apps | Checked |
|---|---|---|---|---|
| [Process store orders from webhook to supplier, shipping, CRM and ERP...](orders-and-fulfilment/process-store-orders-from-webhook-to-supplier-shipping-crm-and-erp-wit/README.md) | Verifies the store webhook signature, de-duplicates by order id, checks supplier stock, then raises the purchase order, shipping label, customer... | n8n |  | lint and import |
| [Transport Request Intake Lite](orders-and-fulfilment/transport-request-intake-lite/README.md) | Free n8n workflow for normalizing a simple transport request and validating required fields. | n8n |  | lint and import |
