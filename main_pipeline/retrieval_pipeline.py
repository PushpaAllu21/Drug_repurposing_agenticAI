from src.ingestion import fetch_papers
from src.preprocessing import chunk_data
from src.embedding import create_vector_store

from src.hybrid_retrieval import (
    hybrid_search
)


def retrieval_pipeline(query):

    print("\nFETCHING PAPERS...\n")

    papers = fetch_papers(
        query,
        limit=5
    )

    # =========================
    # VALIDATE PAPERS
    # =========================

    if not papers:

        print("No papers retrieved")

        return []

    print(
        f"Papers fetched: {len(papers)}"
    )

    # =========================
    # CHUNK DOCUMENTS
    # =========================

    print("\nCHUNKING DOCUMENTS...\n")

    docs = chunk_data(papers)

    # =========================
    # VALIDATE CHUNKS
    # =========================

    if not docs:

        print("No document chunks created")

        return []

    print(
        f"Chunks created: {len(docs)}"
    )

    # =========================
    # CREATE VECTOR STORE
    # =========================

    print("\nCREATING VECTOR STORE...\n")

    db = create_vector_store(docs)

    # =========================
    # RETRIEVAL
    # =========================

    print("\nRUNNING HYBRID RETRIEVAL...\n")

    retrieved_docs = hybrid_search(

        db,

        query,

        k=5
    )

    return retrieved_docs