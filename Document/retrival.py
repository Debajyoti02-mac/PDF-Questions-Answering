import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from ChromaDB.db import collection 


def retrieve(query: str, document_id: str):

    result = collection.query(
        query_texts=[query],
        n_results=3,
        where={"document_id": document_id} # i use here bec it will search the from given pdf not every pdf 
    )

    return result["documents"][0]