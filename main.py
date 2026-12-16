from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel

from Document.ingestion import load_pdf
from Document.chunking import chunk_spliter
from Document.storage import store_documents
from Document.quiz import start_quiz, quiz_chat
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="PDF AI Quiz System")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "https://debajyoti02-mac.github.io"
    ],
    allow_methods=["*"],
    allow_headers=["*"],
)
# Request models
class QuizRequest(BaseModel):
    document_id: str


class ChatRequest(BaseModel):
    session_id: str
    message: str


# 1. Upload PDF
@app.post("/upload")
def upload_pdf(file: UploadFile = File(...)):

    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(400, "Only PDF files are allowed.")

    filebytes = file.file.read()

    documents = load_pdf(filebytes=filebytes)

    chunks = chunk_spliter(documents)

    if not chunks:
        raise HTTPException(400, "No text found in PDF.")

    document_id = store_documents(chunks=chunks)

    return {
        "status": "success",
        "document_id": document_id,
        "filename": file.filename,
        "total_chunks": len(chunks)
    }


# 2. Start quiz
@app.post("/start-quiz")
def create_quiz(request: QuizRequest):

    result = start_quiz(request.document_id)

    if "error" in result:
        raise HTTPException(404, result["error"])

    return result


# 3. Continuous conversation
@app.post("/chat")
def chat(request: ChatRequest):

    result = quiz_chat(
        request.session_id,
        request.message
    )

    if "error" in result:
        raise HTTPException(404, result["error"])

    return result