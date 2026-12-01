# Engineering, IT and security

DevOps, monitoring, security and infrastructure.

27 entries. Lens: Company. Back to the [map](../../README.md).

| Area | Entries |
|---|---|
| [devops and monitoring](#devops-and-monitoring) | 12 |
| [integration patterns](#integration-patterns) | 9 |
| [security](#security) | 6 |

## Devops and monitoring

| Workflow | What it does | Tool | Apps | Checked |
|---|---|---|---|---|
| [ChatGPT Automatic Code Review in Gitlab MR](devops-and-monitoring/chatgpt-automatic-code-review-in-gitlab-mr/README.md) | Automates code reviews in GitLab merge requests using ChatGPT. | n8n | AI nodes; OpenAI | lint and import |
| [Detect Empty Workflow Outputs with an Optional Keptick Receipt](devops-and-monitoring/detect-empty-workflow-outputs-with-an-optional-keptick-receipt/README.md) | Check distinct completed-record IDs, including empty and malformed output. Runs locally without an account; sending a count-only Keptick receipt is... | n8n |  | lint and import |
| [Disk Space Watchdog with Tiered Thresholds](devops-and-monitoring/disk-space-watchdog-with-tiered-thresholds/README.md) | Check disk usage over SSH on a schedule, warn at 80% and 90%, and alert only when a mountpoint changes level - no repeated alerts for the same full... | n8n | EmailSend; Ssh; Telegram | lint and import |
| [Docker Compose Controller via Webhook](devops-and-monitoring/docker-compose-controller-via-webhook/README.md) | Start or stop Docker Compose services on your server via authenticated HTTP POST request with n8n + SSH. | n8n | Ssh | lint and import |
| [IT Ops AI SlackBot Workflow - Chat with your knowledge base](devops-and-monitoring/it-ops-ai-slackbot-workflow-chat-with-your-knowledge-base/README.md) | Creates an AI Slackbot for IT Operations, enabling users to chat with a knowledge base to retrieve information and get answers directly within Slack. | n8n | Slack | lint and import |
| [Linux System Update via Webhook](devops-and-monitoring/linux-system-update-via-webhook/README.md) | Linux System Update via Webhook. See the sticky notes in the workflow for setup. | n8n | Ssh | lint and import |
| [n8n Failed Execution Doctor](devops-and-monitoring/n8n-failed-execution-doctor/README.md) | Diagnose exported failed n8n execution data locally, identify the failing node, classify common root causes such as 401/403, 429, timeouts, network,... | n8n |  | lint and import |
| [n8n Silent Workflow Check](devops-and-monitoring/n8n-silent-workflow-check/README.md) | Finds workflows that are active but have not run — the failure that produces no failed execution, so an error workflow never fires for it. Compares... | n8n |  | lint and import |
| [Proxmox AI Agent with n8n and Generative AI Integration](devops-and-monitoring/proxmox-ai-agent-with-n8n-and-generative-ai-integration/README.md) | API Key for Proxmox Create Credentails ensure to create credentials in Proxmox Data Center as API Key and then create credentails. | n8n | Gmail; Telegram | lint and import |
| [Query n8n Credentials with AI SQL Agent](devops-and-monitoring/query-n8n-credentials-with-ai-sql-agent/README.md) | 🚨Required You'll need an n8n API key. Note: available workflows will be scoped to your key. | n8n | N8n | lint and import |
| [Uptime Ping Alert](devops-and-monitoring/uptime-ping-alert/README.md) | Pings a URL every 5 minutes and notifies Telegram only when the up/down state actually changes (no repeated alerts while it stays down). No external... | n8n | Telegram | lint and import |
| [Visual Regression Testing with Apify and AI Vision Model](devops-and-monitoring/visual-regression-testing-with-apify-and-ai-vision-model/README.md) | Part A. Generate Base Images Before we can run our visual regression tests, we must generate a series of base screenshots to compare against. | n8n | Google Drive; Google Sheets; Linear | lint and import |

## Integration patterns

| Workflow | What it does | Tool | Apps | Checked |
|---|---|---|---|---|
| [API Schema Extractor](integration-patterns/api-schema-extractor/README.md) | Extracts API schemas from web services for documentation or integration purposes. | n8n | Google Drive; Google Sheets | lint and import |
| [Audit a Public Page and Build an Automation Acceptance Pack](integration-patterns/audit-a-public-page-and-build-an-automation-acceptance-pack/README.md) | Validate one public URL, collect bounded integration-readiness evidence, generate launch gates and acceptance tests, and route the result for... | n8n |  | lint and import |
| [Claude Smart Webhook AI Router](integration-patterns/claude-smart-webhook-ai-router/README.md) | Routes incoming webhook requests by Anthropic Claude AI classification. Claude analyzes each payload and routes to support, technical, sales, or... | n8n |  | lint and import |
| [Docsify example](integration-patterns/docsify-example/README.md) | Main Docsify webhook In response, n8n serves the main html page with the Docsify JS library Single page requests Docsify may request default pages... | n8n | ExecuteCommand; N8n; ReadWriteFile | lint and import |
| [Fan-Out Broadcast and Merge](integration-patterns/fan-out-broadcast-and-merge/README.md) | Template: Fan-out/merge para broadcast multi-canal - Objetivo: Disparar em paralelo para múltiplos canais e consolidar. | n8n |  | lint and import |
| [Komos Regulated Browser Ops Task Queue](integration-patterns/komos-regulated-browser-ops-task-queue/README.md) | Queues a [Komos](https://www.komos.ai/) browser automation task from n8n for CRA, banking, or insurance portal operations with audit-ready run... | n8n |  | lint and import |
| [Resilient REST API Sync with Retries, Validation, and Sanitized Errors](integration-patterns/resilient-rest-api-sync-with-retries-validation-and-sanitized-errors/README.md) | Demonstrates a credential-free REST API sync with bounded retries, record normalization, schema validation, and sanitized failure output. | n8n |  | lint and import |
| [Scalable Webhook Orchestrator](integration-patterns/scalable-webhook-orchestrator/README.md) | Template: Orquestrador Webhook Escalável - Objetivo: Roteia ações (ping/process) e responde rápido. | n8n |  | lint and import |
| [Synthetic Candidate Intake Reliability Harness](integration-patterns/synthetic-candidate-intake-reliability-harness/README.md) | Runs six credential-free synthetic tests for candidate-intake deduplication, idempotency, partial-failure resume, invalid-input quarantine, and... | n8n |  | lint and import |

## Security

| Workflow | What it does | Tool | Apps | Checked |
|---|---|---|---|---|
| [Analyze & Sort Suspicious Email Contents with ChatGPT](security/analyze-sort-suspicious-email-contents-with-chatgpt/README.md) | Analyzes suspicious emails using ChatGPT, classifies them, and can generate screenshots for review. Helps identify and sort potentially dangerous... | n8n | Gmail; Jira; MicrosoftOutlook | lint and import |
| [Analyze Suspicious Email Contents with ChatGPT Vision](security/analyze-suspicious-email-contents-with-chatgpt-vision/README.md) | Uses both text and image analysis (ChatGPT Vision) to evaluate suspicious emails. Extracts screenshots, analyzes headers and content, and flags... | n8n | Gmail; Jira; MicrosoftOutlook | lint and import |
| [Detect toxic language in Telegram messages](security/detect-toxic-language-in-telegram-messages/README.md) | Monitors Telegram chats and flags messages containing toxic language using AI moderation. | n8n | GooglePerspective; Telegram | lint and import |
| [Enhance Security Operations with the Qualys Slack Shortcut Bot!](security/enhance-security-operations-with-the-qualys-slack-shortcut-bot/README.md) | Creates a Slack shortcut bot for Qualys to enhance security operations, allowing users to trigger actions like creating reports or starting... | n8n |  | lint and import |
| [Signed Webhook HMAC Guard with Timestamp Window](security/signed-webhook-hmac-guard-with-timestamp-window/README.md) | Verifies HMAC-SHA256 against the exact raw JSON body, checks a signed timestamp window and event ID, and returns a generic 401 before any business... | n8n |  | lint and import |
| [Venafi Cloud Slack Cert Bot](security/venafi-cloud-slack-cert-bot/README.md) | Provides a Slack bot that interacts with Venafi Cloud for certificate management, allowing users to check certificate status, receive alerts, or... | n8n | Slack; VenafiTlsProtectCloud | lint and import |
