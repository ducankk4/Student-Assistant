from src.vectordb.chroma import ChromaDB
from config import top_k_result
from langchain_classic.retrievers import EnsembleRetriever
from langchain_community.retrievers import BM25Retriever
from langchain_core.documents import Document

class RAGService:
    def __init__(self):
        self.chroma_vector_store = ChromaDB().initialize_vector_store()
        # self.db_name = db_name
        
    def similarity_retriver(self,query : str) :
        vector_store = self.chroma_vector_store
        docs = vector_store.similarity_search(query, k = top_k_result)
        return docs
    
    def hybrid_retrieval(self, query : str):
        """ combine similarity search and BM25 retrieval"""

        raw_docs = self.chroma_vector_store.get()
        documents = [
            Document(page_content= doc.page_content, metadata = doc.metadata)
            for doc in zip(raw_docs['documents'], raw_docs['metadatas'])
        ]
        bm25_retriever = BM25Retriever.from_documents(documents= documents, kwargs= top_k_result)
        similarity_retriever = self.chroma_vector_store.as_retriever(
            search_type = 'similarity',
            search_kwargs = {'k': top_k_result}
        )
        hybrid_retriever = EnsembleRetriever(
            retrievers= [bm25_retriever, similarity_retriever],
            weights= [0.4, 0.6]
        )
        return hybrid_retriever.invoke(query)



    