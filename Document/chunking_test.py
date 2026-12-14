from ingestion import load_pdf
from chunking import chunk_spliter
from pathlib import Path

documents = load_pdf(Path("economics_research_reference.pdf").read_bytes())

chunks = chunk_spliter(documents)

print(len(chunks))
print(chunks[0])