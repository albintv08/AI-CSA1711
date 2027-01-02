
# Task 9 – Record Experimental Performance

## Objective
Record and analyse the experimental performance of BFS, DFS and IDDFS for the hospital medicine-delivery robot.

## Files
- `graph.py` – Hospital graph representation.
- `bfs.py` – Breadth-First Search implementation.
- `dfs.py` – Depth-First Search implementation.
- `iddfs.py` – Iterative Deepening Depth-First Search implementation.
- `performance_analysis.py` – Measures execution time, nodes expanded, successors examined and path length.
- `Task_9_Report.md` – Experimental report.

## Test Cases
1. Normal search: Pharmacy to Ward B.
2. Start is the goal: Pharmacy to Pharmacy.
3. Goal does not exist: Pharmacy to Unknown Location.

## Execution

Run from the repository root:

```powershell
python "Task-9/performance_analysis.py"
```

## Result
The experimental performance of all three search algorithms was recorded and analysed across three test cases.
