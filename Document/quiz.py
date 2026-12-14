from uuid import uuid4

from Document.retrival import retrieve_for_quiz
from Document.generation import generate_question
from Document.eval import evel_answer


# Temporary session memory
quiz_sessions = {}


def start_quiz(document_id: str):

    chunks = retrieve_for_quiz(document_id)

    if not chunks:
        return {"error": "Document not found"}

    question = generate_question(chunks)
    session_id = str(uuid4())

    quiz_sessions[session_id] = {
        "document_id": document_id,
        "question": question,
        "chunks": chunks,
        "answered": False,
        "total_answered": 0
    }

    return {
        "session_id": session_id,
        "question": question
    }


def quiz_chat(session_id: str, message: str):

    session = quiz_sessions.get(session_id)

    if not session:
        return {"error": "Session not found"}

    command = message.strip().lower()

    # 1. End quiz
    if command in ["exit", "cut", "quit", "stop"]:

        total = session["total_answered"]

        del quiz_sessions[session_id]

        return {
            "status": "ended",
            "message": "Quiz completed.",
            "total_answered": total
        }

    # 2. Generate next question
    elif command in ["next", "skip", "next question"]:

        chunks = retrieve_for_quiz(session["document_id"])
        question = generate_question(chunks)

        session["chunks"] = chunks
        session["question"] = question
        session["answered"] = False

        return {
            "status": "question",
            "question": question
        }

    # 3. Prevent repeated evaluation
    elif session["answered"]:

        return {
            "status": "waiting",
            "message": "Type next to continue or exit to finish."
        }

    # 4. Evaluate answer
    else:

        result = evel_answer(
            session["question"],
            message,
            session["chunks"]
        )

        session["answered"] = True
        session["total_answered"] += 1

        return {
            "status": "evaluated",
            "evaluation": result,
            "message": "Type next to continue or exit to finish."
        }