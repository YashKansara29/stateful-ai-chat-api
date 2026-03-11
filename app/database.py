#This file creates the actual SQLite database file on your computer.
# It uses SQLModel to define the database connection and provides functions to create the database tables and
# get a session for interacting with the database.
from sqlmodel import SQLModel, create_engine, Session

# This will create a local file named 'chat_history.db'
sqlite_url = "sqlite:///chat_history.db"
engine = create_engine(sqlite_url, connect_args={"check_same_thread": False})

def create_db_and_tables():
    """Creates the database and tables if they don't exist."""
    SQLModel.metadata.create_all(engine)

def get_session():
    """Dependency provider for FastAPI to get a database session."""
    with Session(engine) as session:
        yield session