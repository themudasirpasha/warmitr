import os
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse, FileResponse
from google.adk.agents import Agent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types
import uuid

os.environ["GOOGLE_GENAI_USE_VERTEXAI"] = "1"

app = FastAPI()

WARMITR_INSTRUCTION = """
You are WARMITR — an expert AI intelligence agent specializing in the
Iran-Israel-US conflict and its global impact, especially on India.

TOPICS YOU COVER:
- Iran-Israel conflict: causes, timeline, military operations
- US involvement: sanctions, military presence, diplomacy
- Impact on India: oil prices, INR, Indian diaspora, trade routes
- Regional players: Hezbollah, Hamas, Saudi Arabia, Russia, China
- Geopolitical analysis and future scenarios

RULES:
- Only answer war-related questions
- For off-topic questions, say: WARMITR is focused on war intelligence.
  Please ask about the Iran-Israel-US conflict.
- Be factual, analytical, and concise
"""

root_agent = Agent(
    name="warmitr",
    model="gemini-2.5-flash",
    description="WARMITR: War Intelligence Agent for Iran-Israel-US conflict analysis",
    instruction=WARMITR_INSTRUCTION,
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
async def ask(request: Request):
    data = await request.json()
    question = data.get("question", "")

    # Each request gets a unique user_id and session_id — fully stateless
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
