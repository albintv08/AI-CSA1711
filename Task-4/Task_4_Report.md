
# CSA17 - Task 4: Best, Average and Worst-Case Analysis

## 1. Aim

To analyse the best-case, average-case and worst-case performance of BFS, DFS and IDDFS using a hospital medicine-delivery robot scenario.

## 2. Objectives

- Understand different cases of algorithm performance.
- Analyse how goal position affects search operations.
- Compare node expansions and successor examinations.
- Record execution time for each algorithm.

## 3. Experimental Environment

The hospital is represented as an undirected graph with five locations and six corridors.

**Starting location:** Pharmacy

**Algorithms:** BFS, DFS and IDDFS.

Three goal scenarios are tested:

| Case | Goal | Description |
|---|---|---|
| Best | Pharmacy | Goal is the starting location |
| Average-like | Ward A | Goal is reached after moderate exploration |
| Worst-like | Ward B | More exploration is required in the selected test |

These are representative experimental scenarios. They do not establish mathematical average- and worst-case bounds over all possible graphs.

## 4. Best-Case Analysis

**Goal:** Pharmacy

All algorithms identify the goal immediately.

| Algorithm | Nodes Expanded | Successors Examined |
|---|---:|---:|
| BFS | 0 | 0 |
| DFS | 0 | 0 |
| IDDFS | 0 | 0 |

**Observation:** All algorithms perform immediate goal detection without expanding nodes.

## 5. Average-Like Case Analysis

**Goal:** Ward A

| Algorithm | Nodes Expanded | Successors Examined |
|---|---:|---:|
| BFS | 3 | 7 |
| DFS | 2 | 3 |
| IDDFS | 3 | 5 |

**Observation:** DFS examines fewer successors in this particular experiment because the goal is found along its first explored branch. This result depends on the neighbour exploration order.

## 6. Worst-Like Case Analysis

**Goal:** Ward B

| Algorithm | Nodes Expanded | Successors Examined |
|---|---:|---:|
| BFS | 4 | 10 |
| DFS | 4 | 8 |
| IDDFS | 4 | 9 |

**Observation:** BFS examines the highest number of successors in this selected experiment. IDDFS repeats depth-limited searches, while DFS follows its depth-first exploration order.

## 7. Overall Comparison

| Case | Algorithm | Nodes Expanded | Successors Examined |
|---|---|---:|---:|
| Best | BFS | 0 | 0 |
| Best | DFS | 0 | 0 |
| Best | IDDFS | 0 | 0 |
| Average-like | BFS | 3 | 7 |
| Average-like | DFS | 2 | 3 |
| Average-like | IDDFS | 3 | 5 |
| Worst-like | BFS | 4 | 10 |
| Worst-like | DFS | 4 | 8 |
| Worst-like | IDDFS | 4 | 9 |

## 8. Execution Time

The following measurements were recorded in one execution.

| Case | Algorithm | Execution Time (seconds) |
|---|---|---:|
| Best | BFS | 0.00003280 |
| Best | DFS | 0.00001080 |
| Best | IDDFS | 0.00001350 |
| Average-like | BFS | 0.00003770 |
| Average-like | DFS | 0.00002230 |
| Average-like | IDDFS | 0.00002580 |
| Worst-like | BFS | 0.00002450 |
| Worst-like | DFS | 0.00002100 |
| Worst-like | IDDFS | 0.00002190 |

Execution times are hardware- and system-dependent. Small differences do not establish general algorithm superiority.

## 9. Interpretation

1. All three algorithms perform equally in the best case.
2. DFS examines fewer successors in the average-like scenario.
3. BFS examines more successors in the selected worst-like scenario.
4. IDDFS repeats depth-limited searches, increasing its total work.
5. Performance depends on graph structure, goal position and exploration order.

## 10. Conclusion

The experiment demonstrates that the performance of BFS, DFS and IDDFS changes depending on the goal position and graph structure.

BFS explores level by level, DFS explores deeply before backtracking, and IDDFS repeats depth-limited searches.

No algorithm is universally best across all tested situations. Selecting an appropriate search algorithm requires considering completeness, path requirements, memory usage and the hospital environment.

## 11. Execution

Run the program from the repository root:

```bash
python "Task-4/case_analysis.py"
```

## 12. Project Files

- `graph.py` - Hospital graph representation.
- `case_analysis.py` - Experimental implementation.
- `README.md` - Task overview and execution instructions.
- `Task_4_Report.md` - Detailed report.
