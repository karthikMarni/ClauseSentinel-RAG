from langchain_chroma import Chroma
from legallens.embeddings import get_embeddings
from uuid import uuid4


def create_vector_store(chunks):

    embeddings = get_embeddings()

    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        collection_name=f"contract_{uuid4().hex}"
    )

    return vector_store


def retrieve_documents(vector_store, query, k=3):

    results = vector_store.similarity_search(
        query=query,
        k=k
    )

    return results