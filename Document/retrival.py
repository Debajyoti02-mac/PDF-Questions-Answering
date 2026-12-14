import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from ChromaDB.db import collection
import random

def retrieve_for_quiz(document_id: str) -> list[str]:

    result = collection.get(
        where={"document_id": document_id}
    )

    chunks = result["documents"] or []

    if not chunks:
        return []

    return random.sample(
        chunks,
        min(3, len(chunks))
    )