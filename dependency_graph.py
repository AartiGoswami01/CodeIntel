import os

def build_dependency_graph(repository_data):
    graph = {}
    module_map = {}

    # Map module names to file paths
    for file in repository_data:
        if file["filename"].lower().endswith(".py"):
            module_name = os.path.splitext(file["filename"])[0]
            module_map.setdefault(module_name, []).append(file["path"])

    # Identify dependencies
    for file in repository_data:
        if "analysis" not in file:
            continue

        file_path = file["path"]
        graph[file_path] = []

        imports = file["analysis"]["imports"]

        for imported in imports:
            module_name = imported["module"]

            # Handle simple absolute imports
            if "." in module_name:
                continue

            candidates = module_map.get(module_name, [])

            if len(candidates) == 1:
                dependency = candidates[0]

                if (
                    dependency != file_path
                    and dependency not in graph[file_path]
                ):
                    graph[file_path].append(dependency)

    return graph
