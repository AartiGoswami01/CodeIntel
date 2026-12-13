
from scanner import scan_repository
from analyzer import analyze_repository
from storage import save_data, load_data
from dependency_graph import build_dependency_graph
from graph_analyzer import (
    create_graph,
    analyze_graph,
    visualize_graph
)


def main():
    data = scan_repository(".")

    print("Total files scanned:", len(data))

    data = analyze_repository(data)
    print("Code analysis completed!")

    graph = build_dependency_graph(data)
    save_data(graph, "dependency_graph.json")

    G = create_graph(graph)

    metrics = analyze_graph(G)
    save_data(metrics, "graph_metrics.json")

    visualize_graph(G)

    print("Total nodes:", metrics["total_nodes"])
    print("Total edges:", metrics["total_edges"])
    print("Has cycles:", metrics["has_cycles"])

    if save_data(data):
        loaded_data = load_data()

        if loaded_data is not None:
            print("Total files loaded:", len(loaded_data))


if __name__ == "__main__":
    main()
