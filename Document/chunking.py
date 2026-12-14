from langchain_text_splitters import RecursiveCharacterTextSplitter 
from langchain_core.documents import Document

def chunk_spliter(documents:list[Document])->list[Document]:
    spliter = RecursiveCharacterTextSplitter(
        chunk_size=1800 , chunk_overlap=200 
    )
    chunks = spliter.split_documents(documents)

    return chunks