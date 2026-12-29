# Task 5 - Asymptotic Analysis

## Subject
Artificial Intelligence (CSA17)

## Objective
To analyse the asymptotic time and space complexity of BFS, DFS and IDDFS for the hospital medicine-delivery robot.

## Hospital Graph
- Vertices (V): 5
- Edges (E): 6
- Starting location: Pharmacy
- Goal location: Ward B

## Complexity Summary

| Algorithm | Time Complexity | Auxiliary Space |
|---|---|---|
| BFS | O(V + E) | O(V) |
| DFS | O(V + E) | O(V) |
| IDDFS | O(b^d) | O(b * d) |

These are standard textbook bounds. The implementation's path copying can add extra time and memory overhead.

## Files
- `asymptotic_analysis.py` - Python program displaying the asymptotic analysis.
- `Task_5_Report.md` - Detailed task report.

## How to Run

```bash
python "Task-5/asymptotic_analysis.py"