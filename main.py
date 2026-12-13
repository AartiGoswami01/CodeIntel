
from scanner import scan_repository
from analyzer import analyze_repository
from storage import save_data, load_data
from dependency_graph import build_dependency_graph


def main():
    data = scan_repository(".")

    print("Total files scanned:", len(data))

    data = analyze_repository(data)

    print("Code analysis completed!")

    graph = build_dependency_graph(data)

    print("Dependency graph generated!")

    save_data(graph, "dependency_graph.json")

    if save_data(data):
        loaded_data = load_data()

        if loaded_data is not None:
            print("Total files loaded:", len(loaded_data))


if __name__ == "__main__":
    main()
