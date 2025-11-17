from src.rag_service import RAGService

if __name__ == "__main__":
    rag = RAGService(db_name="chroma")
    query = "Sinh viên ngành công nghệ thông tin học mấy năm thì ra trường"
    docs  = rag.get_relevant_documents(query)
    if docs:
        for doc in docs:
            print(doc)
            print("---------------------------")
    else:
        print("No relevant documents found.")