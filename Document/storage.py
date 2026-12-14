import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from uuid import uuid4
from langchain_core.documents import Document
from ChromaDB.db import collection

def store_documents(chunks: list[Document]) -> str:

    document_id = str(uuid4())

    collection.add(
        ids=[
            f"{document_id}_{i}"
            for i in range(len(chunks))
        ],
        documents=[
            i.page_content for i in chunks
        ],
        metadatas=[
            {**i.metadata, "document_id": document_id}
            for i in chunks
        ]
    )

    return document_id