
# Task 8 - Implement and Test Search Algorithms

## Objective
Implement and test BFS, DFS and IDDFS algorithms for the hospital medicine-delivery robot.

## Hospital Environment
- Locations (vertices): 5
- Corridors (edges): 6
- Starting location: Pharmacy
- Goal location: Ward B

## Files
| File | Description |
|---|---|
| graph.py | Hospital graph representation |
| bfs.py | Breadth-First Search implementation |
| dfs.py | Depth-First Search implementation |
| iddfs.py | Iterative Deepening DFS implementation |
| test_algorithms.py | Executes and evaluates all test cases |
| Task_8_Report.md | Detailed experiment report |

## Test Cases
1. Normal search: Pharmacy to Ward B.
2. Start is the goal: Pharmacy to Pharmacy.
3. Goal does not exist: Pharmacy to Unknown Location.

## Execution

Run the following command from the repository root:

```powershell
python "Task-8/test_algorithms.py"
```

## Results Summary
- All three algorithms completed all three test cases.
- BFS and IDDFS found a two-edge path in the normal search.
- DFS found a four-edge path.
- All algorithms correctly handled the start-equals-goal case.
- All algorithms returned None when the goal did not exist.

## Conclusion
The three search algorithms were successfully implemented and tested. Their path selection and search effort differed across the test cases.
