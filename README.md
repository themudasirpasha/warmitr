# ⚔ WARMITR — War Intelligence Briefing System

An AI-powered war intelligence agent specializing in real-time analysis of the **Iran-Israel-US conflict** and its impact on India.

Built with **Google ADK + Gemini 2.5 Flash + Vertex AI**, deployed on **Cloud Run**.

## 🚀 Live Demo
[https://warmitr-83574091904.us-central1.run.app](https://warmitr-83574091904.us-central1.run.app)

## 🛠 Stack
- **Google ADK** — Agent Development Kit
- **Gemini 2.5 Flash** — via Vertex AI
- **Google Search Tool** — real-time news & updates
- **FastAPI** — HTTP API server
- **Docker + Cloud Run** — containerized deployment

## 📌 Features
- Real-time war updates using Google Search
- Structured intelligence briefings
- Impact analysis on India (oil, INR, diaspora)
- Geopolitical analysis and future scenarios
- REST API via FastAPI with Swagger UI at `/docs`

## 🔧 Deploy
```bash
gcloud run deploy warmitr --source . --region us-central1
```

## 📡 API
`POST /ask` — Send a question, get an intelligence briefing
```json
{
  "question": "What is the current status of Iran-Israel war?"
}
```