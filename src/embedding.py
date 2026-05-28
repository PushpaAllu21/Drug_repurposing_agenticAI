import os
from langchain_community.embeddings import (
    HuggingFaceEmbeddings
)

from langchain_community.vectorstores import (
    FAISS
)


def create_vector_store(documents):

    if not documents:

        raise ValueError(
            "No documents provided "
            "for embedding"
        )

    embedding = HuggingFaceEmbeddings(

        model_name="all-MiniLM-L6-v2"
    )

    if os.path.exists("embeddings/index.faiss"):

        db = FAISS.load_local(

        "embeddings",

        embedding,

        allow_dangerous_deserialization=True
    )

    else:

        db = FAISS.from_documents(

        documents,

        embedding
    )

    db.save_local("embeddings")


    return db
