from main_pipeline.retrieval_pipeline import retrieval_pipeline


def literature_agent(query):

    retrieved_docs = retrieval_pipeline(query)

    return retrieved_docs