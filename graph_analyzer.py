
import networkx as nx
import matplotlib.pyplot as plt


def create_graph(dependency_data):
    G = nx.DiGraph()

    for file, dependencies in dependency_data.items():
        G.add_node(file)

        for dependency in dependencies:
            G.add_edge(file, dependency)

    return G


def analyze_graph(G):
    analysis = {
        "total_nodes": G.number_of_nodes(),
        "total_edges": G.number_of_edges(),
        "in_degree": dict(G.in_degree()),
        "out_degree": dict(G.out_degree()),
        "has_cycles": not nx.is_directed_acyclic_graph(G)
    }

    return analysis


def visualize_graph(G, output_path="dependency_graph.png"):
    plt.figure(figsize=(12, 8))

    pos = nx.spring_layout(G, seed=42)

    nx.draw_networkx(
        G,
        pos,
        with_labels=True,
        node_color="skyblue",
        node_size=2200,
        font_size=8,
        arrows=True
    )

    plt.title("CodeIntel Dependency Graph")
    plt.axis("off")
    plt.tight_layout()

    plt.savefig(output_path, dpi=150)
    plt.close()

    print("Graph visualization saved!")
