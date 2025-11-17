from typing import List
from langchain_core.documents import Document
from src.embedding.google_embed import GoogleEmbedding
from langchain_chroma import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter
import os
from config import GOOGLE_API_KEY, GOOGLE_EMBEDDING_MODEL, CHROMA_DB_PATH, DATA_EXTRACTED_PATH, COLLECTION_NAME
from src.logger import logger

class IngesData:
    def __init__(self):
        self.data_extracted_path = DATA_EXTRACTED_PATH

    def chunking_text(self) -> List[str]:
        try:
            with open(self.data_extracted_path, 'r', encoding='utf-8') as f:
                full_text = f.read()
            text_splitter = RecursiveCharacterTextSplitter(
                chunk_size = 1000,
                chunk_overlap =150
            )
            texts = text_splitter.split_text(full_text)
        except Exception as e:
            logger.warning("cant read extracted data file")
            raise e
        
        return texts
    
    def schema_texts_to_document(self) -> List[Document]:
        """schema texts to Document object in langchain"""
        texts = self.chunking_text()
        docs = []
        for i, text in enumerate(texts):
            metadata = {"chunk" : i}
            doc = Document(page_content=text, metadata = metadata)
            docs.append(doc)
        return docs
    
class ChromaDB:
    def __init__(self):
        self.ingest_data = IngesData()
        self.embedding = GoogleEmbedding(api_key=GOOGLE_API_KEY, model=GOOGLE_EMBEDDING_MODEL)
        self.persist_directory = CHROMA_DB_PATH
        self.api_key = GOOGLE_API_KEY
        self.collection_name = COLLECTION_NAME
    
    def initialize_vector_store(self):
        embedding = self.embedding
        chroma_vector_store_path = os.path.join(self.persist_directory, "chroma.sqlite3")
        if not os.path.exists(chroma_vector_store_path):
            logger.info("_________________creating new chroma vector store_________________")
            docs = self.ingest_data.schema_texts_to_document()
            vector_store = Chroma.from_documents(
                documents = docs,
                embedding= embedding,
                persist_directory= self.persist_directory,
                collection_name= self.collection_name
            )
            logger.info("________________-created chroma vector store succeessfully___________________")
            
        else:
            logger.info("___________________loading existing chroma vector store_______________")
            vector_store = Chroma(
                persist_directory= self.persist_directory,
                embedding_function = embedding,
                collection_name= self.collection_name
            )
            logger.info("_____________loaded chroma vector store successfully__________________")
        
        return vector_store
    

    


    