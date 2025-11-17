from dotenv import load_dotenv
import os

load_dotenv()

DATA_PATH = r"data\SO TAY SINH VIEN K51.pdf"
DATA_EXTRACTED_PATH = r"data\extracted_text.txt"
CHROMA_DB_PATH = r"vector_store\chroma"
COLLECTION_NAME = "student_assistant"


GROQ_API_KEY = os.getenv("GROQ_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

EMBEDDING_MODEL_VN = "text-embedding-3-large"
GOOGLE_EMBEDDING_MODEL = "gemini-embedding-001"

top_k_result = 5
chunk_size = 1000
chunk_overlap = 150
