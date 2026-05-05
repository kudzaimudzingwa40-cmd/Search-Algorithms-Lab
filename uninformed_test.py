# Import the search functions from your other files
from bfs import bfs
from dfs import dfs
from id_dfs import id_dfs

# 1. Edit the graph definition as an adjacency list (dictionary)
# This represents the tree shown in the diagram in lab 4.pdf
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['G'],
    'F': [],
    'G': []
}

def run_tests():
    start_node = 'A'
    goal_node = 'G'
    
    # 2. Update the function calls with correct inputs
    # The tree depth to reach 'G' is 3 (A -> B -> E -> G)
    max_depth_limit = 3 

    print("--- Uninformed Search Results ---")

    # Breadth-First Search
    print("\nStarting Breadth-First Search (BFS):")
    bfs_path = bfs(graph, start_node, goal_node)
    print(f"Path found: {bfs_path}")

    # Depth-First Search
    print("\nStarting Depth-First Search (DFS):")
    dfs_path = dfs(graph, start_node, goal_node)
    print(f"Path found: {dfs_path}")

    # Iterative Deepening DFS
    print("\nStarting Iterative Deepening DFS (IDDFS):")
    # Using the depth limit identified from lab 4.pdf
    iddfs_path = id_dfs(graph, start_node, goal_node, max_depth_limit)
    print(f"Path found: {iddfs_path}")

if __name__ == "__main__":
    run_tests()