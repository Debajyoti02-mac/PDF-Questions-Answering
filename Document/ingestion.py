from langchain_community.document_loaders import PyPDFLoader 
from langchain_core.documents import Document 
from tempfile import TemporaryDirectory


# Sandbox 
from pathlib import Path

SANDBOX = Path("./sandbox")
SANDBOX.mkdir(parents=True, exist_ok=True)

# Loader 
def load_pdf(filebytes:bytes)->list[Document]:
    
    with TemporaryDirectory(dir=SANDBOX) as temp_dir:
        # create file path 
        filepath = Path(temp_dir)/"document.pdf"
        filepath.write_bytes(filebytes)
        loader = PyPDFLoader(file_path=str(filepath))
        documents = loader.load()
    return documents 

