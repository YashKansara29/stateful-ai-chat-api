#We fetch the history, format it for Gemini, and save the new responses.
# This file is the heart of the application. It defines the FastAPI app, sets up the database, and
# implements the main chat endpoint.
# When a user sends a message, we save it to the database, fetch the entire conversation history, format
# it according to Gemini's requirements, and then call the Gemini API to get a response. Finally, 
# we save the AI's response back to the database and return it to the user.
import os
import uuid
from typing import List
from fastapi import FastAPI, Depends, HTTPException
from sqlmodel import Session, select
from pydantic import BaseModel
from google.genai import Client
from google.genai import types
from dotenv import load_dotenv
from fastapi.middleware.cors import CORSMiddleware
from app.database import create_db_and_tables, get_session
from app.models import Message

# Setup
load_dotenv()
client = Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL_NAME = 'gemini-2.5-flash'

# Initialize App
app = FastAPI(title="Stateful AI Chat API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"], # Allows your React frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
@app.on_event("startup")
def on_startup():
    create_db_and_tables()

# Pydantic models for incoming requests
class ChatRequest(BaseModel):
    session_id: str | None = None  # If None, we create a new session
    message: str

class ChatResponse(BaseModel):
    session_id: str
    reply: str

@app.post("/chat", response_model=ChatResponse)
def chat_endpoint(request: ChatRequest, db: Session = Depends(get_session)):
    # 1. Handle Session ID
    session_id = request.session_id or str(uuid.uuid4())
    
    # 2. Save the incoming User Message to the Database
    user_msg = Message(session_id=session_id, role="user", content=request.message)
    db.add(user_msg)
    db.commit()

    # 3. Retrieve Chat History for this Session
    statement = select(Message).where(Message.session_id == session_id).order_by(Message.timestamp)
    history = db.exec(statement).all()

    # 4. Format History for Gemini's strict requirements
    formatted_contents = []
    for msg in history:
        # The new SDK requires specific Content objects
        formatted_contents.append(
            types.Content(role=msg.role, parts=[types.Part.from_text(text=msg.content)])
        )

    # 5. Call Gemini API with the full conversation history
    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=formatted_contents
        )
        ai_reply = response.text
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    # 6. Save the AI's Response to the Database
    ai_msg = Message(session_id=session_id, role="model", content=ai_reply)
    db.add(ai_msg)
    db.commit()

    # 7. Return to the user
    return ChatResponse(session_id=session_id, reply=ai_reply)