import ast

def analyze_python_code(content):
    analysis = {
        "functions": [],
        "classes": [],
        "imports": [],
        "calls": []
    }

    try:
        tree = ast.parse(content)

    except SyntaxError as e:
        analysis["error"] = str(e)
        return analysis

    for node in ast.walk(tree):

        # Extract functions
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            function_data = {
                "name": node.name,
                "arguments": [
                    arg.arg for arg in node.args.args
                ],
                "start_line": node.lineno,
                "end_line": node.end_lineno
            }

            analysis["functions"].append(function_data)

        # Extract classes and methods
        elif isinstance(node, ast.ClassDef):
            class_data = {
                "name": node.name,
                "methods": [
                    item.name for item in node.body
                    if isinstance(
                        item, (ast.FunctionDef, ast.AsyncFunctionDef)
                    )
                ],
                "start_line": node.lineno,
                "end_line": node.end_lineno
            }

            analysis["classes"].append(class_data)

        # Extract normal imports
        elif isinstance(node, ast.Import):
            for alias in node.names:
                analysis["imports"].append({
                    "module": alias.name,
                    "alias": alias.asname,
                    "line": node.lineno
                })

        # Extract from-import statements
        elif isinstance(node, ast.ImportFrom):
            for alias in node.names:
                analysis["imports"].append({
                    "module": "." * node.level + (node.module or ""),
                    "name": alias.name,
                    "alias": alias.asname,
                    "line": node.lineno
                })

        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                call_name = node.func.id

            elif isinstance(node.func, ast.Attribute):
                call_name = ast.unparse(node.func)

            else:
                continue

            analysis["calls"].append({
                "name": call_name,
                "line": node.lineno
            })

    return analysis


def analyze_repository(repository_data):
    for file in repository_data:

        if file["filename"].lower().endswith(".py"):
            file["analysis"] = analyze_python_code(
                file["content"]
            )

    return repository_data
