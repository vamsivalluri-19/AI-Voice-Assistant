from langchain.vectorstores import FAISS
from langchain.embeddings import OpenAIEmbeddings

class RAGService:

    def search_docs(
        self,
        query
    ):

        db = FAISS.load_local(
            "knowledge_base",
            OpenAIEmbeddings()
        )

        docs = db.similarity_search(
            query
        )

        return docs