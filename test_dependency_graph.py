
from dependency_graph import build_dependency_graph
from analyzer import analyze_python_code


def test_dependency_graph():
    data = [
        {
            "filename": "main.py",
            "path": "main.py",
            "analysis": {
                "imports": [{"module": "scanner"}]
            }
        },
        {
            "filename": "scanner.py",
            "path": "scanner.py",
            "analysis": {"imports": []}
        }
    ]

    graph = build_dependency_graph(data)

    assert graph["main.py"] == ["scanner.py"]


def test_external_import():
    data = [
        {
            "filename": "main.py",
            "path": "main.py",
            "analysis": {
                "imports": [{"module": "math"}]
            }
        }
    ]

    assert build_dependency_graph(data)["main.py"] == []


def test_empty_repository():
    assert build_dependency_graph([]) == {}


def test_function_call():
    result = analyze_python_code("print('Hello')")

    assert result["calls"][0]["name"] == "print"


def test_attribute_call():
    result = analyze_python_code("os.walk('.')")

    assert result["calls"][0]["name"] == "os.walk"
