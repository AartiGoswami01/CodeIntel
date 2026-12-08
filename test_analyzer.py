from analyzer import analyze_python_code, analyze_repository

def test_function_extraction():
    code = "def add(a, b): return a + b"

    result = analyze_python_code(code)

    assert result["functions"][0]["name"] == "add"
    assert result["functions"][0]["arguments"] == ["a", "b"]


def test_class_extraction():
    code = "class Student: pass"

    result = analyze_python_code(code)

    assert result["classes"][0]["name"] == "Student"


def test_method_extraction():
    code = """
class Calculator:
    def add(self, a, b):
        return a + b
"""

    result = analyze_python_code(code)

    assert result["classes"][0]["methods"] == ["add"]


def test_import_extraction():
    result = analyze_python_code("import os")

    assert result["imports"][0]["module"] == "os"


def test_from_import():
    result = analyze_python_code("from math import sqrt")

    assert result["imports"][0]["module"] == "math"
    assert result["imports"][0]["name"] == "sqrt"


def test_invalid_syntax():
    result = analyze_python_code("def hello(")

    assert "error" in result


def test_line_numbers():
    result = analyze_python_code(
        "def greet():\n    print('Hello')"
    )

    assert result["functions"][0]["start_line"] == 1
    assert result["functions"][0]["end_line"] == 2


def test_repository_analysis():
    data = [
        {
            "filename": "sample.py",
            "content": "def add(a, b): return a + b"
        }
    ]

    result = analyze_repository(data)

    assert result[0]["analysis"]["functions"][0]["name"] == "add"
