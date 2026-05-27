from src.ingestion import fetch_papers
from src.preprocessing import chunk_data
from src.embedding import create_vector_store

from src.hybrid_retrieval import hybrid_search


def retrieval_pipeline(query):

    print("\nFETCHING PAPERS...\n")

    papers = fetch_papers(
        query,
        limit=5
    )

    print("\nCHUNKING DOCUMENTS...\n")

    docs = chunk_data(papers)

    print("\nCREATING VECTOR STORE...\n")

    db = create_vector_store(docs)

    print("\nRUNNING HYBRID RETRIEVAL...\n")

    retrieved_docs = hybrid_search(
        db,
        query,
        k=5
    )

    return retrieved_docs