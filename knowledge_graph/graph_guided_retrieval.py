from src.hybrid_retrieval import (
    hybrid_search
)


def graph_guided_retrieval(

    db,
    query,
    graph_entities
):

    enhanced_query = (

        query
        + " "
        + " ".join(graph_entities)
    )

    results = hybrid_search(

        db,
        enhanced_query,
        k=5
    )

    return results