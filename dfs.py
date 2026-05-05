def dfs(graph, start, goal):
    stack = [start]
    visited = set()
    parent = {start: None}

    while stack:
        current = stack.pop()

        if current == goal:
            # Reconstruct the path
            path = []
            while current:
                path.append(current)
                current = parent[current]
            return path[::-1]

        if current not in visited:
            visited.add(current)
            # We reverse the neighbors to maintain a standard left-to-right 
            # search order when using a stack
            for neighbor in reversed(graph.get(current, [])):
                if neighbor not in visited:
                    parent[neighbor] = current
                    stack.append(neighbor)
    return None