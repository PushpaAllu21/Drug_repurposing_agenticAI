import matplotlib.pyplot as plt
import networkx as nx


def visualize_graph(graph):

    plt.figure(figsize=(12, 8))

    pos = nx.spring_layout(graph)

    nx.draw(
        graph,
        pos,
        with_labels=True,
        node_size=2500,
        font_size=8
    )

    plt.show()