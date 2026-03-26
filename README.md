# WARMITR - War Intelligence Agent

An AI agent built with ADK + Gemini 2.5 Flash + Vertex AI, deployed on Cloud Run.

## Stack
- ADK (Agent Development Kit)
- Gemini 2.5 Flash via Vertex AI
- FastAPI
- Docker + Cloud Run

## Usage
Open the Cloud Run URL in browser and start chatting!

## Deploy
gcloud builds submit --tag gcr.io/apac-491310/warmitr
gcloud run deploy warmitr --image gcr.io/apac-491310/warmitr --platform managed --region us-central1 --allow-unauthenticated
