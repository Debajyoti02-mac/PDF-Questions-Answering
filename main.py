# Build Fast API CONNECTION 
from fastapi import FastAPI , UploadFile , File , HTTPException 

from Document.ingestion import load_pdf
from Document.chunking import chunk_spliter
from Document.storage import store_documents

# that connect all the root with this name tag as a title 
app = FastAPI(title="PDF Question Answering")

@app.post("/upload")
def upload_pdf(file:UploadFile = File(...)):
    
    # error and valid file name handel 
    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="only PDF are allow to proceed the work")
    
    # read file 
    filebytes = file.file.read()
    
    # extract document 
    documents = load_pdf(filebytes=filebytes)
    
    # generate chunks 
    chunks = chunk_spliter(documents)
    
    if not chunks :
        raise HTTPException(status_code=400 , detail="No text also find out in the pdf")
    
    # store in chromadb 
    docuemnt_id = store_documents(chunks=chunks)
    
    return {
        "status": "success",
        "document_id": docuemnt_id,
        "filename": file.filename,
        "total_chunks": len(chunks)
    }
    
