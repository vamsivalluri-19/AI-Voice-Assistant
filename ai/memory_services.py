import chromadb

client = chromadb.PersistentClient(
    path="./memory/embeddings"
)

collection = client.get_or_create_collection(
    "assistant_memory"
)

class MemoryService:

    def save_memory(
        self,
        question,
        answer
    ):

        collection.add(
            documents=[question + answer],
            ids=[str(hash(question))]
        )

    def search_memory(
        self,
        query
    ):

        return collection.query(
            query_texts=[query],
            n_results=5
        )