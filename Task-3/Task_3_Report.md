
# CSA17 – Artificial Intelligence
## Task 3: Derive Time and Space Complexity

### 1. Aim
To derive and analyse the time and space complexity of BFS, DFS and IDDFS for the hospital medicine-delivery robot problem.

### 2. Graph Representation
The hospital is represented using an adjacency list implemented with Python dictionaries.

- Vertices (V): 5
- Undirected edges (E): 6
- Start: Pharmacy
- Goal: Ward B

Graph construction and storage complexity: O(V + E).

### 3. Time and Space Complexity

#### BFS
BFS uses a FIFO queue and a visited set.

- Standard graph traversal time: O(V + E)
- Standard auxiliary space: O(V)
- This implementation copies complete paths using `path + [neighbor]`.
- Worst-case path-copying overhead can increase time and path storage to O(V²).

Conservative implementation bound:
- Time: O(V² + E)
- Auxiliary space: O(V²)

#### DFS
DFS uses recursion and a visited set.

- Standard graph traversal time: O(V + E)
- Standard auxiliary space: O(V)
- Recursive calls copy complete paths.
- Worst-case path-copying overhead can reach O(V²).

Conservative implementation bound:
- Time: O(V² + E)
- Auxiliary space: O(V²)

#### IDDFS
IDDFS repeatedly performs depth-limited DFS.

Conventional search-tree complexity:
- Time: O(b^d)
- Space: O(bd)

The implementation copies paths and checks membership in the current path. This adds depth-dependent overhead.

A conservative search-tree bound for this implementation:
- Time: O(d × b^d)
- Auxiliary space: O(d²)

Here, b is the branching factor and d is the shallowest goal depth. These are search-tree bounds; actual graph behaviour depends on graph structure and neighbour ordering.

### 4. Experimental Results

The program was executed using:

`python "Task-3/complexity_analysis.py"`

Graph size:
- Vertices: 5
- Edges: 6

| Measurement | BFS | DFS | IDDFS |
|---|---:|---:|---:|
| Nodes expanded | 4 | 4 | 4 |
| Successors examined | 10 | 8 | 9 |
| Execution time (seconds) | 0.00007140 | 0.00003240 | 0.00003780 |

### 5. Observations

- BFS found Pharmacy → Lift → Ward B.
- DFS found Pharmacy → Reception → Ward A → Lift → Ward B.
- IDDFS found Pharmacy → Lift → Ward B.
- DFS had the lowest measured execution time in this particular run.
- Execution times can vary between runs and computers.

### 6. Conclusion

The three search algorithms have different exploration strategies and resource requirements. The analysis demonstrates the importance of considering both theoretical complexity and actual implementation details. In particular, copying complete paths introduces additional time and memory overhead compared with standard implementations that store parent references.
