
from graph_analyzer import create_graph, analyze_graph


def test_graph_creation():
    data = {"A": ["B"], "B": []}

    G = create_graph(data)

    assert G.number_of_nodes() == 2
    assert G.number_of_edges() == 1


def test_degree():
    G = create_graph({
        "A": ["B"],
        "B": []
    })

    result = analyze_graph(G)

    assert result["in_degree"]["B"] == 1
    assert result["out_degree"]["A"] == 1


def test_cyclic_graph():
    G = create_graph({
        "A": ["B"],
        "B": ["A"]
    })

    assert analyze_graph(G)["has_cycles"] is True


def test_acyclic_graph():
    G = create_graph({
        "A": ["B"],
        "B": []
    })

    assert analyze_graph(G)["has_cycles"] is False
