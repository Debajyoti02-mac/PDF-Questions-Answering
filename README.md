# PDF AI Quiz System

An AI-powered quiz backend that generates questions from uploaded PDF documents, evaluates student answers, and supports continuous quiz sessions.

## Features

- PDF text extraction and chunking
- Vector storage with ChromaDB
- AI-generated questions using Groq
- Answer evaluation with scores and feedback
- Session-based quizzes with `next`, `skip`, and `exit` commands
- REST API for Django integration

## Tech Stack

Python, FastAPI, Uvicorn, ChromaDB, Sentence Transformers (`all-MiniLM-L6-v2`), LangChain, ChatGroq (`openai/gpt-oss-120b`), PyPDF, Pydantic and uv.

## Project Structure

```text
.
├── main.py
├── ChromaDB/
│   └── db.py
├── Document/
│   ├── ingestion.py
│   ├── chunking.py
│   ├── storage.py
│   ├── retrival.py
│   ├── generation.py
│   ├── eval.py
│   └── quiz.py
├── VectorDB/          # Generated database
├── sandbox/           # Temporary PDF files
├── pyproject.toml
├── uv.lock
├── .env               # Local secrets (not committed)
└── README.md
```

## Setup

Clone the repository and enter its directory:

```bash
git clone <repository-url>
cd <repository-directory>
uv sync
```

Install uv first if it is not already installed. If dependencies are missing from the project configuration, add them:

```bash
uv add fastapi uvicorn python-multipart chromadb sentence-transformers langchain-community langchain-text-splitters langchain-groq pypdf python-dotenv
```

Create a `.env` file in the project root:

```dotenv
GROQ_API_KEY=your_groq_api_key
```

Get a key from https://console.groq.com/keys. Never commit the `.env` file.

Start the backend:

```bash
uv run uvicorn main:app --reload --port 8001
```

Swagger documentation: http://127.0.0.1:8001/docs

## API Documentation

Base URL: `http://127.0.0.1:8001`

| Method | Endpoint | Description |
|---|---|---|
| POST | `/upload` | Upload and process a PDF |
| POST | `/start-quiz` | Start a quiz and generate the first question |
| POST | `/chat` | Submit an answer, request another question or end the quiz |

### 1. Upload PDF

Content type: `multipart/form-data`. Field name: `file`.

```bash
curl -X POST http://127.0.0.1:8001/upload -F 'file=@document.pdf'
```

Example response:

```json
{
  "status": "success",
  "document_id": "example-document-id",
  "filename": "document.pdf",
  "total_chunks": 20
}
```

### 2. Start Quiz

`POST /start-quiz` with `application/json`:

```json
{"document_id": "example-document-id"}
```

Example response:

```json
{
  "session_id": "example-session-id",
  "question": "What is a large language model?"
}
```

### 3. Submit Answer

`POST /chat` with `application/json`:

```json
{
  "session_id": "example-session-id",
  "message": "A model trained on large amounts of text."
}
```

Example response (evaluation is a Markdown string):

```json
{
  "status": "evaluated",
  "evaluation": "**Score:** 8 / 10\n\n**Feedback:** Good answer.",
  "message": "Type next to continue or exit to finish."
}
```

### 4. Next Question

Send to `/chat`:

```json
{"session_id": "example-session-id", "message": "next"}
```

Example response:

```json
{"status": "question", "question": "What is RLHF?"}
```

### 5. End Quiz

Send to `/chat`:

```json
{"session_id": "example-session-id", "message": "exit"}
```

Example response:

```json
{"status": "ended", "message": "Quiz completed.", "total_answered": 1}
```

Supported commands: `next`, `skip`, `next question`, `exit`, `cut`, `quit`, `stop`. Other messages are treated as answers. After evaluation, the user must request the next question before submitting another answer.

## Django Integration

The Django backend should upload the PDF, retain the returned document ID, start the quiz, and store the returned session ID in the user's Django session. The user should never need to manually enter these IDs.

Install requests in the Django environment:

```bash
pip install requests
```

Example server-side integration helpers: 

```python
import requests

BASE_URL = "http://127.0.0.1:8001"


def upload_pdf(file):
    response = requests.post(
        f"{BASE_URL}/upload",
        files={"file": (file.name, file, "application/pdf")},
        timeout=120,
    )
    response.raise_for_status()
    return response.json()


def start_quiz(document_id):
    response = requests.post(
        f"{BASE_URL}/start-quiz",
        json={"document_id": document_id},
        timeout=120,
    )
    response.raise_for_status()
    return response.json()


def quiz_chat(session_id, message):
    response = requests.post(
        f"{BASE_URL}/chat",
        json={"session_id": session_id, "message": message},
        timeout=120,
    )
    response.raise_for_status()
    return response.json()
```

Use the actual returned IDs, not the example IDs above. Handle `question`, `evaluated`, `waiting`, and `ended` statuses in the frontend. Clear the stored session ID when the quiz ends. Invalid document or session IDs return HTTP 404.

## Architecture

```mermaid
flowchart TD
    A[Django frontend] --> B[FastAPI]
    B --> C[PDF ingestion and chunking]
    C --> D[(ChromaDB)]
    B --> E[Quiz session router]
    E --> D
    E --> F[ChatGroq question generation and evaluation]
    E --> B
    B --> A
```

The quiz retrieves random chunks from the selected document and preserves the same reference chunks for evaluating each question.

## Remote Integration Testing

For short-lived tests, run FastAPI locally and, if cloudflared is installed, start a temporary tunnel:

```bash
cloudflared tunnel --url http://localhost:8001
```

Use the generated HTTPS URL as the Django API base URL. Keep both processes running. The URL may change when the tunnel restarts.

**Security:** The current API has no authentication or document ownership checks. Prefer local testing or an access-controlled tunnel. Do not expose sensitive PDFs or an unrestricted API publicly. Retrieved PDF text is sent to Groq for question generation and evaluation.

## Current Limitations

- In-memory sessions disappear when the server restarts; use a single server worker for this prototype.
- Questions may repeat.
- Evaluation is Markdown rather than structured score fields.
- Cumulative scoring, authentication, upload limits and production error handling are not implemented.
- Django integration is pending.

## Project Status

Core backend MVP: basic upload, question generation, evaluation, next and exit flows tested. Production deployment and Django integration remain future work.
