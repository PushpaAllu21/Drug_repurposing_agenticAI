def query_related_drugs(graph, disease_name):

    disease_name = disease_name.lower().strip()

    related_drugs = set()

    for node1, node2, data in graph.edges(data=True):

        node1_clean = str(node1).lower().strip()
        node2_clean = str(node2).lower().strip()

        # Match disease
        if disease_name in node1_clean:

            # Check if second node is drug
            node_type = graph.nodes[node2].get(
                "node_type"
            )

            if node_type == "drug":
                related_drugs.add(node2_clean)

        elif disease_name in node2_clean:

            node_type = graph.nodes[node1].get(
                "node_type"
            )

            if node_type == "drug":
                related_drugs.add(node1_clean)

    return list(related_drugs)