from langchain_core.documents import Document

from legallens.vector_store import (
    create_vector_store,
    retrieve_documents
)


documents = [
    Document(
        page_content="The tenant must pay monthly rent of Rs. 15000."
    ),
    Document(
        page_content="The security deposit is Rs. 50000."
    ),
    Document(
        page_content="The tenant must provide 30 days notice before leaving."
    ),
    Document(
        page_content="Pets are not allowed inside the property."
    ),
    Document(
        page_content="The landlord is responsible for major repairs."
    )
]

vector_store = create_vector_store(documents)

print("Vector database created successfully!")

query = "How much should I pay every month?"

results = retrieve_documents(
    vector_store,
    query,
    k=3
)

print("\nQuestion:", query)

for i, result in enumerate(results, start=1):

    print(f"\nResult {i}:")
    print(result.page_content)