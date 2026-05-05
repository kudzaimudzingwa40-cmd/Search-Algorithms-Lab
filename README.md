Search Algorithms Implementation
This project provides a Python implementation and comparative analysis of BFS, DFS, and IDDFS algorithms to solve tree traversal problems from the CMPG 313 (Artificial Intelligence) module.

Algorithm Comparison
Breadth-First Search (BFS): Visits nodes layer-by-layer (A, B, C, D, E, F, G). It uses a Queue and finds node G last.

Depth-First Search (DFS): Prioritizes depth (A, B, D, E, G, C, F). It uses a Stack, reaching leaf node D first and ending at node F.

Iterative Deepening DFS (IDDFS): Repeats DFS with increasing depth limits. At depth limit 2, it cannot "see" node G at depth 3.

Key Technical Insights
Root Necessity: IDDFS restarts from node A in every iteration to reach deeper levels.

Shortest Path: BFS guarantees the shortest path in unweighted graphs, while DFS does not.

Leaf Discovery: Node D is the first leaf node encountered in a standard left-to-right DFS.
