def dls(graph, current, goal, depth, path, visited):
    if depth == 0 and current == goal:
        return path + [current]
    if depth > 0:
        visited.add(current)
        for neighbor in graph.get(current, []):
            if neighbor not in visited:
                result = dls(graph, neighbor, goal, depth - 1, path + [current], visited)
                if result is not None:
                    return result
    return None

def id_dfs(graph, start, goal, max_depth):
    for depth in range(max_depth + 1):
        visited = set()
        result = dls(graph, start, goal, depth, [], visited)
        if result is not None:
            return result
    return None