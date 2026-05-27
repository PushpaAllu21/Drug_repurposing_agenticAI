def rank_drugs(graph):

    drug_scores = {}

    for node in graph.nodes():

        node_type = graph.nodes[node].get(
            "node_type"
        )

        if node_type == "drug":

            connections = len(
                list(graph.neighbors(node))
            )

            drug_scores[node] = connections

    ranked = sorted(
        drug_scores.items(),
        key=lambda x: x[1],
        reverse=True
    )

    return ranked