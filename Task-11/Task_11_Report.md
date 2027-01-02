# Task 11 - Recommend and Defend Final Design

## Objective
Compare BFS, DFS, IDDFS and UCS to select the most suitable search algorithm for the hospital medicine-delivery robot.

## Files
- `graph.py` - Hospital map and corridor travel costs.
- `bfs.py` - Breadth-First Search.
- `dfs.py` - Depth-First Search.
- `iddfs.py` - Iterative Deepening Depth-First Search.
- `ucs.py` - Uniform Cost Search.
- `recommendation_analysis.py` - Compares all four algorithms.
- `Task_11_Report.md` - Written analysis and final recommendation.

## Final Recommendation
Uniform Cost Search (UCS).

## Experimental Result
UCS identifies the minimum-cost route:

Pharmacy -> Lift -> Ward A -> Ward B

Total travel time: 8 seconds.