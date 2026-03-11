#This file defines how we store conversations in the database using Python OOP.
# We use SQLModel to create a Message class that represents each message in a chat session. 
# Each message has an ID, session ID, role (user or model), content, and timestamp.
from typing import Optional
from sqlmodel import Field, SQLModel
from datetime import datetime, timezone

class Message(SQLModel, table=True):
    """Represents a single message in a chat session."""
    id: Optional[int] = Field(default=None, primary_key=True)
    session_id: str = Field(index=True, description="Unique ID for the chat thread")
    role: str = Field(description="Either 'user' or 'model'")
    content: str = Field(description="The text content of the message")
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))