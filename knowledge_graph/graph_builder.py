import networkx as nx

from src.entity_normalization import normalize_entity


def build_knowledge_graph(entity_outputs):

    graph = nx.Graph()

    for item in entity_outputs:

        entities = item["entities"]

        # NORMALIZE ENTITIES
        
        drugs = [
            normalize_entity(d)
            for d in entities.get("drugs", [])
        ]

        proteins = [
            normalize_entity(p)
            for p in entities.get("proteins", [])
        ]

        diseases = [
            normalize_entity(d)
            for d in entities.get("diseases", [])
        ]

        pathways = [
            normalize_entity(p)
            for p in entities.get("pathways", [])
        ]

        
        # DRUG → PROTEIN
        
        for drug in drugs:

            graph.add_node(
                drug,
                node_type="drug"
            )

            for protein in proteins:

                graph.add_node(
                    protein,
                    node_type="protein"
                )

                graph.add_edge(
                    drug,
                    protein,
                    relation="targets",
                    confidence=0.8
                )

        # PROTEIN → DISEASE
        
        for protein in proteins:

            graph.add_node(
                protein,
                node_type="protein"
            )

            for disease in diseases:

                graph.add_node(
                    disease,
                    node_type="disease"
                )

                graph.add_edge(
                    protein,
                    disease,
                    relation="associated_with",
                    confidence=0.7
                )

        
        # DISEASE → PATHWAY
        

        for disease in diseases:

            graph.add_node(
                disease,
                node_type="disease"
            )

            for pathway in pathways:

                graph.add_node(
                    pathway,
                    node_type="pathway"
                )

                graph.add_edge(
                    disease,
                    pathway,
                    relation="involves",
                    confidence=0.75
                )

    
    # SAVE GRAPH


    nx.write_gml(
        graph,
        "knowledge_graph/biomedical_graph.gml"
    )

    print(
        f"Knowledge graph nodes: {graph.number_of_nodes()}"
    )

    print(
        f"Knowledge graph edges: {graph.number_of_edges()}"
    )

    return graph