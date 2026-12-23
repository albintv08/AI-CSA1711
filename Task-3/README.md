
# Task 3 – Time and Space Complexity Analysis

## Assignment
CSA17 – Artificial Intelligence

## Objective
Derive and analyse the time and space complexity of BFS, DFS and IDDFS for the hospital medicine-delivery robot problem.

## Files

| File | Purpose |
|---|---|
| `graph.py` | Represents the hospital as an adjacency-list graph |
| `complexity_analysis.py` | Implements and compares BFS, DFS and IDDFS |

## Hospital Graph
- Locations (vertices): 5
- Corridors (undirected edges): 6
- Starting location: Pharmacy
- Goal location: Ward B

## Algorithms
1. Breadth-First Search (BFS)
2. Depth-First Search (DFS)
3. Iterative Deepening Depth-First Search (IDDFS)

## Run the Program

From the repository root:

```powershell
python "Task-3/complexity_analysis.py"
```

## Experimental Results

| Measurement | BFS | DFS | IDDFS |
|---|---:|---:|---:|
| Nodes expanded | 4 | 4 | 4 |
| Successors examined | 10 | 8 | 9 |
| Execution time (seconds) | 0.00007140 | 0.00003240 | 0.00003780 |

Execution times are measurements from one run and may vary between systems.

## Conclusion
The task compares the theoretical and measured resource requirements of three uninformed search algorithms. It also examines the additional overhead caused by copying complete paths in the Python implementations.
