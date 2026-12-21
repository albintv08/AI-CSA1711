
# Hospital Medicine-Delivery Robot
## Task 1 and Task 2 – Agent Design and Basic Operations

## Task 1: Design Agent and Search Algorithms (5 Marks)

### 1.1 Problem Description

The objective is to design an intelligent hospital medicine-delivery robot that finds a route from the hospital pharmacy to a requested ward.

The hospital is represented as an undirected weighted graph G = (V, E).

- Vertices (V): Hospital locations such as Pharmacy, Reception, Lift, Ward A and Ward B.
- Edges (E): Corridors connecting the locations.
- Edge weights: Estimated corridor travel time in seconds.

### 1.2 PEAS Description

| Component | Description |
|---|---|
| Performance Measure | Minimum delivery time, accurate delivery, safety and reliability |
| Environment | Hospital corridors, pharmacy, reception, lifts and wards |
| Actuators | Motors, wheels, steering and medicine-delivery mechanism |
| Sensors | Cameras, LiDAR, ultrasonic sensors, location sensors and obstacle detectors |

### 1.3 Environment Classification

For the simplified graph-search problem, the environment is classified as:

- Fully observable: All hospital locations and corridor connections are known.
- Deterministic: Each movement leads to the intended connected location.
- Sequential: Each movement affects the next decision.
- Static: The graph is assumed not to change during planning.
- Discrete: Locations and actions are represented as discrete states.
- Single-agent: Only one robot is considered.

In a real hospital, moving people, temporary obstacles and uncertain sensor readings can make the environment partially observable and dynamic.

### 1.4 Problem Formulation

| Element | Definition |
|---|---|
| Initial State | Pharmacy |
| State Space | All accessible hospital locations |
| Actions | Move to an adjacent location |
| Transition Model | Movement through a connected corridor |
| Goal Test | Check whether the robot has reached the requested ward |
| Path Cost | Sum of travel times along the selected route |

### 1.5 Search Algorithms

**Breadth-First Search (BFS)**

BFS explores locations level by level using a FIFO queue. It finds a path with the minimum number of edges when a solution exists. It is optimal when all actions have equal cost, but not necessarily when corridor travel times differ.

**Depth-First Search (DFS)**

DFS explores one path as deeply as possible before backtracking. It uses recursion or a stack. It generally requires less memory than BFS but does not guarantee the shortest path.

**Iterative Deepening Depth-First Search (IDDFS)**

IDDFS repeatedly performs depth-limited DFS, increasing the depth limit until it finds the goal. It combines the completeness advantages of breadth-oriented search with the lower memory usage of depth-first search, under suitable finite-branching assumptions.

### 1.6 Hospital Graph

The graph contains these corridor connections:

| Connection | Travel Time |
|---|---:|
| Pharmacy – Reception | 4 seconds |
| Pharmacy – Lift | 3 seconds |
| Reception – Ward A | 5 seconds |
| Lift – Ward A | 2 seconds |
| Lift – Ward B | 6 seconds |
| Ward A – Ward B | 3 seconds |

### 1.7 Algorithm Outputs

The implemented algorithms produced the following paths:

- BFS: Pharmacy → Lift → Ward B
- DFS: Pharmacy → Reception → Ward A → Lift → Ward B
- IDDFS: Pharmacy → Lift → Ward B

These algorithms search by depth or number of edges, not by weighted travel time.

For example, BFS finds a two-edge path with a travel time of 9 seconds. However, Pharmacy → Lift → Ward A → Ward B takes 8 seconds over three edges. Therefore, BFS does not guarantee the minimum travel time in this weighted graph.

Uniform-Cost Search or Dijkstra's algorithm would be more appropriate when the objective is to minimise total travel time.

---

## Task 2: Identify Basic Operation (2 Marks)

### 2.1 Basic Operations

The following operations are counted to analyse the search algorithms:

**Nodes Expanded:** The number of locations whose neighbouring locations are examined by the algorithm.

**Successors Examined:** The number of neighbour entries checked while exploring the graph, including neighbours that may already have been visited.

For IDDFS, operations are counted across all depth-limited search iterations.

### 2.2 Experimental Results

The comparison program was executed using the same hospital graph, starting location and destination for all three algorithms.

| Algorithm | Nodes Expanded | Successors Examined |
|---|---:|---:|
| BFS | 4 | 10 |
| DFS | 4 | 8 |
| IDDFS | 4 | 9 |

### 2.3 Analysis

- BFS examined 10 successors, the highest count in this experiment.
- DFS examined 8 successors, the lowest count in this experiment.
- IDDFS examined 9 successors because it repeats depth-limited searches.
- BFS and IDDFS returned the same path.
- DFS returned a longer path in this particular graph.

### 2.4 Conclusion

The experiment demonstrates that BFS, DFS and IDDFS explore the same graph differently and perform different numbers of basic operations.

The number of operations depends on graph structure, neighbour ordering, search implementation and stopping conditions. These experimental results are specific to the implemented hospital graph and should not be treated as universal performance rankings.
