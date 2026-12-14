import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from retrival import retrieve_for_quiz
from generation import generate_question
from eval import evel_answer

document_id = "04b24713-1552-4809-8ce5-28dc756a5094"

chunks = retrieve_for_quiz(document_id)

question = generate_question(chunks)

print("Question:", question)

user_answer = input("\nYour answer: ")

result = evel_answer(
    question,
    user_answer,
    chunks
)

print("\nEvaluation:\n", result)