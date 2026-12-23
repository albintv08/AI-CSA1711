# CSA17 – Task 4: Best, Average and Worst-Case Analysis

## 1. Aim

To analyse the best-case, average-case and worst-case performance of Breadth-First Search (BFS), Depth-First Search (DFS), and Iterative Deepening Depth-First Search (IDDFS) using a hospital medicine-delivery robot scenario.

## 2. Objectives

- Understand the different cases of algorithm performance.
- Analyse how the position of the goal affects search operations.
- Compare BFS, DFS and IDDFS using node expansions and successor examinations.
- Record execution time for each algorithm.
- Interpret experimental observations.

## 3. Experimental Environment

The hospital environment is represented as an undirected graph containing five locations and six corridors.

**Locations:**
- Pharmacy
- Reception
- Lift
- Ward A
- Ward B

**Starting location:** Pharmacy

**Algorithms tested:** BFS, DFS and IDDFS.

The experiment uses three goal scenarios:

| Case | Goal | Description |
|---|---|---|
| Best case | Pharmacy | Goal is the starting location. |
| Average-like case | Ward A | Goal is reached after a moderate search. |
| Worst-like case | Ward B | Goal requires more exploration in the selected test. |

Note: These are representative experimental scenarios. They do not establish the mathematical average or worst case over every possible graph.

## 4. Best-Case Analysis

The best case occurs when the robot is already at its destination.

**Goal:** Pharmacy

All three algorithms identify the goal immediately without expanding any nodes or examining successors.

| Algorithm | Nodes Expanded | Successors Examined |
|---|---:|---:|
| BFS | 0 | 0 |
| DFS | 0 | 0 |
| IDDFS | 0 | 0 |

**Observation:** All algorithms demonstrate immediate goal detection. This is the best possible outcome for the selected implementation.

## 5. Average-Like Case Analysis

The average-like scenario uses Ward A as the destination.

The robot starts at Pharmacy and explores the graph until it reaches Ward A.

| Algorithm | Nodes Expanded | Successors Examined |
|---|---:|---:|
| BFS | 3 | 7 |
| DFS | 2 | 3 |
| IDDFS | 3 | 5 |

**Observation:** DFS examines fewer successors in this particular experiment because the goal is found along the first explored branch. BFS and IDDFS perform additional exploration.

This does not mean DFS is always more efficient. Its performance depends on the graph structure and the order in which neighbours are explored.

## 6. Worst-Like Case Analysis

The worst-like scenario uses Ward B as the destination.

The robot must explore more of the hospital graph before finding the destination.

| Algorithm | Nodes Expanded | Successors Examined |
|---|---:|---:|
| BFS | 4 | 10 |
| DFS | 4 | 8 |
| IDDFS | 4 | 9 |

**Observation:** BFS examines the highest number of successors in this experiment. IDDFS performs repeated depth-limited searches, while DFS follows its depth-first exploration order.

These results describe this particular test case rather than a universal ranking of the algorithms.

## 7. Overall Experimental Comparison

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

## 8. Execution Time Measurements

The following execution times were recorded during one run of the Python program.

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

Execution times are hardware- and system-dependent. Small differences should not be treated as proof of general algorithm superiority.

## 9. Interpretation

1. All three algorithms perform equally well in the best case because the goal is already at the starting location.
2. In the average-like case, DFS performs fewer successor examinations because of the neighbour exploration order.
3. In the worst-like case, BFS examines more successors than DFS and IDDFS in this experiment.
4. IDDFS repeats depth-limited searches, which can increase the number of operations.
5. The number of nodes expanded, successors examined and execution time provide different measures of algorithm performance.

## 10. Conclusion

The experiment demonstrates that the performance of BFS, DFS and IDDFS changes depending on the location of the goal and the structure of the search graph.

BFS explores nodes level by level, DFS explores one branch deeply before backtracking, and IDDFS repeatedly performs depth-limited searches.

The results show that no single algorithm performs best in every tested situation. The selection of a search algorithm should consider completeness, path requirements, memory usage and the structure of the hospital environment.

**Task 4 successfully demonstrates the experimental comparison of best-, average-like and worst-like search scenarios using BFS, DFS and IDDFS.**

## 11. Source Code

GitHub project folder: `Task-4/`

Files:
- `graph.py` – Hospital graph representation.
- `case_analysis.py` – Best-, average-like and worst-like case experiment.

Execution command:

`python "Task-4/case_analysis.py"`