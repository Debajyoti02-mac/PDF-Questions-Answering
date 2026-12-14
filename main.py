import warnings
warnings.filterwarnings('ignore')

# Its vector DB storing data from Given PDF 
import chromadb 
from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction 

# Client [it connect collection] -> middle person 
client = chromadb.PersistentClient(path="./VectorDB")
# create collection 
collection = client.get_or_create_collection(name="Collection",embedding_function=SentenceTransformerEmbeddingFunction(model_name="all-MiniLM-L6-v2"))

