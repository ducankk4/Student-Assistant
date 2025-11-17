from src.vectordb.chroma import ChromaDB
from config import top_k_result

class RAGService:
    def __init__(self, db_name : str):
        self.chromadb = ChromaDB()
        self.db_name = db_name
    def get_relevant_documents(self,query : str) :
        if self.db_name == "chroma":
            vector_store = self.chromadb.initialize_vector_store()
            docs = vector_store.similarity_search(query, k = top_k_result)
            return docs
        

    