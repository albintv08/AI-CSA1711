
# Task 8 – Implement and Test Search Algorithms

## 1. Aim

To implement and test Breadth-First Search (BFS), Depth-First Search (DFS), and Iterative Deepening Depth-First Search (IDDFS) for the hospital medicine-delivery robot.

## 2. Hospital Environment

The hospital is represented as an undirected graph.

- Vertices: 5
- Edges: 6
- Starting location: Pharmacy
- Goal location: Ward B

### Locations
Pharmacy, Reception, Lift, Ward A, Ward B.

### Corridors and Travel Times

| Corridor | Travel Time |
|---|---:|
| Pharmacy – Reception | 4 |
| Pharmacy – Lift | 3 |
| Reception – Ward A | 5 |
| Lift – Ward A | 2 |
| Lift – Ward B | 6 |
| Ward A – Ward B | 3 |

## 3. Algorithms Implemented

### Breadth-First Search (BFS)
BFS uses a queue and explores locations level by level. It finds a path with the minimum number of edges in an unweighted search problem.

### Depth-First Search (DFS)
DFS explores one branch deeply before backtracking. It may return a longer path depending on the order in which neighbours are explored.

### Iterative Deepening DFS (IDDFS)
IDDFS repeatedly performs depth-limited DFS with increasing depth limits until the goal is found or the maximum depth is reached.

## 4. Test Cases

Three test cases were executed for all algorithms.

1. Normal search: Pharmacy to Ward B.
2. Start is the goal: Pharmacy to Pharmacy.
3. Goal does not exist: Pharmacy to Unknown Location.

## 5. Experimental Results

### Test Case 1 – Normal Search

| Measurement | BFS | DFS | IDDFS |
|---|---:|---:|---:|
| Path | Pharmacy → Lift → Ward B | Pharmacy → Reception → Ward A → Lift → Ward B | Pharmacy → Lift → Ward B |
| Nodes expanded | 4 | 4 | 4 |
| Successors examined | 10 | 8 | 9 |
| Execution time (seconds) | 0.00059690 | 0.00001040 | 0.00001250 |

### Test Case 2 – Start Is the Goal

| Measurement | BFS | DFS | IDDFS |
|---|---:|---:|---:|
| Path | Pharmacy | Pharmacy | Pharmacy |
| Nodes expanded | 0 | 0 | 0 |
| Successors examined | 0 | 0 | 0 |
| Execution time (seconds) | 0.00000970 | 0.00000590 | 0.00000640 |

### Test Case 3 – Goal Does Not Exist

| Measurement | BFS | DFS | IDDFS |
|---|---:|---:|---:|
| Path | None | None | None |
| Nodes expanded | 5 | 5 | 105 |
| Successors examined | 12 | 12 | 255 |
| Execution time (seconds) | 0.00001040 | 0.00000670 | 0.00006250 |

## 6. Analysis and Discussion

- BFS found a two-edge path in the normal search.
- DFS returned a four-edge path because it explored the Reception branch first.
- IDDFS found the same two-edge path as BFS.
- All algorithms returned the starting location immediately when the start was already the goal.
- All algorithms correctly returned None when the goal did not exist.
- IDDFS expanded more nodes and examined more successors in the unreachable-goal test because it repeated searches with increasing depth limits.

Execution times are measured values from one run and may vary between executions.

The algorithms do not use corridor travel-time weights when selecting paths. A path with fewer edges is not necessarily the path with the lowest total travel time.

## 7. Conclusion

BFS, DFS and IDDFS were successfully implemented and tested using the hospital graph. All three algorithms handled the three test cases correctly.

The experiment demonstrated differences in path selection and search effort. For a real hospital robot that must minimize total weighted travel time, Uniform Cost Search or Dijkstra's algorithm would be more appropriate.

## 8. Result

The implementation and testing of all three search algorithms were completed successfully. The experimental results were recorded and analysed.
