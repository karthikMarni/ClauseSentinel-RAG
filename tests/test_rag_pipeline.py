
from langchain_core.documents import Document

from legallens.vector_store import create_vector_store
from legallens.rag_pipeline import generate_answer


documents = [
    Document(
        page_content="The monthly rent is Rs. 15000.",
        metadata={"paragraph": 1}
    ),
    Document(
        page_content="The security deposit is Rs. 50000.",
        metadata={"paragraph": 2}
    ),
    Document(
        page_content="The tenant must provide 30 days notice.",
        metadata={"paragraph": 3}
    )
]

vector_store = create_vector_store(documents)

questions = [
    "What is the security deposit?",
    "What is the monthly rent?",
    "What is the notice period?",
    "Is parking available?"
]

for question in questions:

    answer, sources = generate_answer(
        vector_store,
        question,
        k=3
    )

    print("\nQuestion:", question)
    print("Answer:", answer)
    print("-" * 60)
