# Neural Chat Interface: Stateful LLM Architecture

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-green)
![React](https://img.shields.io/badge/React-Frontend-blue)
![Gemini](https://img.shields.io/badge/Google-Gemini%202.5%20Flash-orange)
![Database](https://img.shields.io/badge/Database-SQLite-lightgrey)

**Developed by:** Yash  
**Powered by:** Google Gemini AI

---

# Core Aim & Architectural Goal

My ultimate goal as a Computer Science Master's student is to architect complex, autonomous AI Agents. To achieve this, I am transitioning from building basic, stateless API wrappers to engineering stateful, persistent systems.

This project is a deliberate exercise in building a robust Conversational Memory Infrastructure. It bridges a modern React frontend with a FastAPI backend to seamlessly inject historical context into the Google Gemini API.


Key Engineering Highlights:

Stateful Orchestration: Upgraded from stateless task execution to a session-based architecture for continuous conversational memory.

ORM Integration: Leveraged SQLModel (SQLAlchemy) over raw SQL for database management, enabling strict Pydantic data validation before data persistence.

Dynamic Context Injection: Engineered a pipeline to dynamically query a user's chat history and seamlessly pass it into the LLM's context window.

---

# Architecture Overview

```
User (Browser)
      │
      ▼
React Frontend (Vite)
      │
HTTP Requests
      │
      ▼
FastAPI Backend
      │
      ├── Conversation Context Retrieval
      ├── Gemini API Call
      └── Database Persistence
      │
      ▼
SQLite Database
```

---

# Tech Stack

## Backend
- Python
- FastAPI
- SQLModel
- SQLite
- Uvicorn

## AI Integration
- Google Gemini 2.5 Flash
- `google-genai` SDK

## Frontend
- React.js
- Vite
- Vanilla CSS (Flexbox + Responsive Layout)

---

# Project Structure

```
ai-chat-api/
│
├── app/
│   ├── __init__.py
│   ├── database.py
│   ├── main.py
│   └── models.py
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── App.css
│   │   └── main.jsx
│   │
│   ├── package.json
│   └── vite.config.js
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

---

# Setup & Installation Guide

To run this full-stack application locally, open **two terminals**.

---

# 1️⃣ Backend Setup (FastAPI + SQLite)

Navigate to the root directory:

```
ai-chat-api/
```

## Create Virtual Environment

```bash
python -m venv venv
```

Activate environment

### Windows
```bash
.\venv\Scripts\activate
```

### Mac / Linux
```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

Dependencies include:

- fastapi
- uvicorn
- google-genai
- python-dotenv
- sqlmodel

---

## Environment Variables

Create a `.env` file in the root directory:

```
GEMINI_API_KEY=your_api_key_here
```

---

## Start the Backend Server

Ensure your terminal is in the **root folder (`ai-chat-api`)**, not inside `app/`.

```bash
uvicorn app.main:app --reload
```

Backend will run at:

```
http://127.0.0.1:8000
```

The server will automatically create:

```
chat_history.db
```

---

# 2️⃣ Frontend Setup (React + Vite)

Open a **second terminal**.

Navigate to the frontend folder:

```bash
cd frontend
```

Install Node dependencies:

```bash
npm install
```

Run development server:

```bash
npm run dev
```

Frontend will run at:

```
http://localhost:5173
```

Open this URL in your browser to interact with the **Neural Chat Interface**.

---

# API Example

## Send Message

**POST**

```
/chat
```

### Request Body

```json
{
  "message": "Explain reinforcement learning in simple terms"
}
```

### Response

```json
{
  "response": "Reinforcement learning is a machine learning technique where an agent learns by interacting with an environment and receiving rewards for good actions."
}
```

---

# Developer's Log: Troubleshooting & System Bugs

Building this architecture involved real-world debugging. Documenting these ensures reproducible builds.

---

## Issue 1: ModuleNotFoundError

Error:

```
ModuleNotFoundError: No module named 'app'
```

### Cause

The terminal was inside the `app/` directory while running:

```bash
uvicorn app.main:app
```

Python couldn't resolve the module path.

### Solution

Navigate to the root folder:

```bash
cd ..
```

Then run:

```bash
uvicorn app.main:app --reload
```

---

## Issue 2: Vite Crash

Error:

```
TypeError: crypto.hash is not a function
```

### Cause

The system was running an **outdated Node.js version**.

Vite 6 relies on modern **Web Crypto API** support.

### Solution

Upgrade Node.js to the **latest LTS version**.

Download from:

```
https://nodejs.org
```

This completely resolved the frontend build failure.

---

# Future Roadmap (Path to AI Agents)

With stateless generation and conversational memory implemented, the next architectural steps are:

## Retrieval-Augmented Generation (RAG)

- Integrate **Vector Databases**
- Use **ChromaDB**
- Allow AI to retrieve context from **private PDFs / documents**

## Function Calling (Tool Use)

- Implement **JSON schemas**
- Allow Gemini to trigger **Python functions dynamically**

## Multi-Agent Systems

- Planning agent
- Tool agent
- Memory agent

Goal: Build **fully autonomous AI workflows**.

---

# Author

**Yash Kansara**

- AI / ML Enthusiast
- Information Technology Graduate
- Exploring **AI Agents, Robotics, and LLM Architectures**

---

# License

This project is open source and available under the **MIT License**.