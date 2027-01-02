
# Task 12 – Re-evaluate and Adapt the Design

## Objective
Evaluate the hospital medicine-delivery robot when its exact starting location is unknown.

## Changed Requirement
After a power restart or sensor fault, the robot may be located at one of several possible junctions. It must reach the Pharmacy docking station.

## Implementation
1. `graph.py` – Hospital graph representation.
2. `belief_state.py` – Belief-state demonstration.
3. `belief_experiment.py` – Expanded eight-location hospital graph.
4. `bfs_planner.py` – BFS route planner.
5. `sensing_comparison.py` – Belief-state search and local sensor comparison.

## Experimental Results

| Possible locations (k) | Without sensor: states generated | Without sensor: plan length | With sensor: singleton states | With sensor: worst-case plan length |
|---|---:|---:|---:|---:|
| 2 | 3 | 1 | 2 | 1 |
| 4 | 10 | 2 | 4 | 2 |
| 8 | 63 | 5 | 8 | 5 |

## Conclusion
The original BFS algorithm assumes a known starting location. When the starting location is uncertain, the robot must represent its knowledge using a belief state.

Belief-state BFS can search for a common sequence of movement commands that works for all possible starting locations under the experiment's movement model. However, the number of possible belief states can grow rapidly.

A local sensor identifies the exact starting location and allows the robot to use ordinary BFS. Therefore, the recommended adaptation is to use localisation sensing followed by BFS route planning.

The experiment uses a simulated eight-location graph and a simplified movement-command model.
