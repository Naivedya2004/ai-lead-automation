AI-Powered Lead Automation System:

Overview :

This project is a production-oriented AI automation pipeline that processes incoming leads, enriches data, classifies intent, and triggers downstream actions.

It is built using:
- FastAPI (backend services)
- n8n (workflow orchestration)
- Celery + Redis (async processing)



Architecture :

Webhook → n8n Workflow → FastAPI → Celery Worker → Redis Queue → Response → Google Sheets → Slack Notification



Features :

- Input validation
- Data enrichment
- AI-based intent classification
- Async processing with Celery
- Idempotency handling
- Google Sheets storage
- Slack notifications
- Retry & error handling



Tech Stack

- Python (FastAPI)
- Celery + Redis
- n8n
- Docker



Setup Instructions :

Clone Repo :

bash
git clone https://github.com/YOUR_USERNAME/ai-lead-automation.git
cd ai-lead-automation