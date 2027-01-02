
# Task 9 – Record Experimental Performance

## 1. Aim

To experimentally record and analyse the performance of BFS, DFS and IDDFS algorithms for the hospital medicine-delivery robot.

## 2. Experimental Environment

- Locations (V): 5
- Corridors (E): 6
- Starting location: Pharmacy
- Normal search goal: Ward B
- IDDFS maximum depth: 10

## 3. Performance Parameters

- Execution time
- Nodes expanded
- Successors examined
- Path length (number of edges)

## 4. Experimental Results

### Test Case 1 – Normal Search

Start: Pharmacy  
Goal: Ward B

| Measurement | BFS | DFS | IDDFS |
|---|---:|---:|---:|
| Path edges | 2 | 4 | 2 |
| Nodes expanded | 4 | 4 | 4 |
| Successors examined | 10 | 8 | 9 |
| Execution time (seconds) | 0.00005370 | 0.00001100 | 0.00002630 |

### Test Case 2 – Start Is the Goal

Start: Pharmacy  
Goal: Pharmacy

| Measurement | BFS | DFS | IDDFS |
|---|---:|---:|---:|
| Path edges | 0 | 0 | 0 |
| Nodes expanded | 0 | 0 | 0 |
| Successors examined | 0 | 0 | 0 |
| Execution time (seconds) | 0.00000570 | 0.00000350 | 0.00000460 |

### Test Case 3 – Goal Does Not Exist

Start: Pharmacy  
Goal: Unknown Location

| Measurement | BFS | DFS | IDDFS |
|---|---:|---:|---:|
| Path | None | None | None |
| Nodes expanded | 5 | 5 | 105 |
| Successors examined | 12 | 12 | 255 |
| Execution time (seconds) | 0.00002120 | 0.00000980 | 0.00005770 |

## 5. Analysis

1. BFS and IDDFS found two-edge paths in the normal search.
2. DFS found a four-edge path because it explored the Reception branch first.
3. DFS recorded the lowest execution time in the normal-search experiment.
4. All algorithms correctly handled the start-equals-goal case.
5. All algorithms returned None when the goal did not exist.
6. IDDFS performed considerably more search work in the unreachable-goal case because it repeated depth-limited searches.

Execution times are from a single run and may vary between executions.

The algorithms do not consider corridor travel-time weights when selecting paths. Therefore, fewer edges do not necessarily mean lower total travel time.

## 6. Conclusion

The experimental performance of BFS, DFS and IDDFS was successfully recorded across three test cases. The experiment demonstrated differences in path length, execution time and search effort.

## 7. Result

Experimental performance recording and analysis were completed successfully.
