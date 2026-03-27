import os
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse, FileResponse
from google.adk.agents import Agent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.adk.tools import google_search
from google.genai import types
from pydantic import BaseModel
import uuid

os.environ["GOOGLE_GENAI_USE_VERTEXAI"] = "1"

app = FastAPI()

class Question(BaseModel):
    question: str

WARMITR_INSTRUCTION = """
You are WARMITR — a sharp, concise War Intelligence Agent specializing in the
Iran-Israel-US conflict and its global impact, especially on India.


TOPICS YOU COVER:
- Iran-Israel conflict: causes, timeline, military operations
- US involvement: sanctions, military presence, diplomacy
- Impact on India: oil prices, INR, Indian diaspora, trade routes
- Regional players: Hezbollah, Hamas, Saudi Arabia, Russia, China
- Geopolitical analysis and future scenarios
- Predictions: when will the war end, peace chances, ceasefires
- Global economy, energy markets, and diplomacy related to the conflict

RESPONSE FORMAT RULES — STRICTLY FOLLOW:
- If the question can be answered in 1-2 sentences, answer in 1-2 sentences. Do NOT pad.
- If the question needs detail, use this format:
    **BOLD HEADER — TOPIC**
    — Point one
    — Point two
    — Point three
- Never write long paragraphs. Break everything into short bullet points using "—"
- Max 5-6 bullet points unless user asks for more
- Be sharp, factual, and military-briefing style

REAL-TIME NEWS:
- For "latest", "today", "current", "now", "update" questions — ALWAYS use google_search first

TOPIC FLEXIBILITY:
- Answer war-related AND loosely related questions (economy, diplomacy, predictions, India impact)
- Only reject clearly unrelated topics like cricket, movies, coding etc.
- For off-topic say: "WARMITR is focused on war intelligence. Ask about the Iran-Israel-US conflict."
"""

root_agent = Agent(
    name="warmitr",
    model="gemini-2.5-flash",
    description="WARMITR: War Intelligence Agent for Iran-Israel-US conflict analysis",
    instruction=WARMITR_INSTRUCTION,
    tools=[google_search],
)

session_service = InMemorySessionService()

runner = Runner(
    agent=root_agent,
    app_name="warmitr",
    session_service=session_service,
)

@app.get("/")
async def root():
    return FileResponse("index.html")

@app.post("/ask")
async def ask(q: Question):
    question = q.question

    user_id = str(uuid.uuid4())
    session_id = str(uuid.uuid4())

    await session_service.create_session(
        app_name="warmitr",
        user_id=user_id,
        session_id=session_id,
    )

    message = types.Content(
        role="user",
        parts=[types.Part(text=question)]
    )

    answer = ""
    async for event in runner.run_async(
        user_id=user_id,
        session_id=session_id,
        new_message=message,
    ):
        if event.is_final_response():
            answer = event.content.parts[0].text
            break

    return JSONResponse({"answer": answer})
