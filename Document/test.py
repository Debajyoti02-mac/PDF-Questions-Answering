from ingestion import load_pdf
from pathlib import Path
try:
    file_bytes = Path("economics_research_reference.pdf").read_bytes()

    documents = load_pdf(file_bytes)

    print(documents[0].page_content)
except Exception as e :
    print(str(e))