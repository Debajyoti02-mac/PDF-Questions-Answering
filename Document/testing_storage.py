import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
# [file] -> Current Python file
# [.parents] -> document and directory 
# .parents.parents -> project root directory 
# sys.path.insert(): Allows Python to find packages in the project root

from ingestion import load_pdf
from chunking import chunk_spliter
from storage import store_documents
from pathlib import Path

filebytes = Path("economics_research_reference.pdf").read_bytes()

documents = load_pdf(filebytes)

chunks = chunk_spliter(documents)

document_id = store_documents(chunks)

print(document_id)