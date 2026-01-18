import chromadb
from chromadb.utils import embedding_functions

client = chromadb.Client()

embedding_function = embedding_functions.DefaultEmbeddingFunction()

collection = client.get_or_create_collection(
    name="db_schema",
    embedding_function=embedding_function
)


def store_schema(docs):
    for i, doc in enumerate(docs):
        collection.add(
            documents=[doc],
            ids=[str(i)]
        )


def query_schema(question, top_k=1):
    results = collection.query(
        query_texts=[question],
        n_results=top_k
    )
    return results["documents"][0]
