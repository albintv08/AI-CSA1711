
# TASK 12 – RE-EVALUATE AND ADAPT THE DESIGN

## A. Impact Analysis (2 Marks)

The original problem assumed that the robot knew its exact starting location. After a power restart or sensor fault, this assumption changes. The robot now knows only that it is at one of several possible junctions.

The original fully observable assumption is no longer valid because the robot cannot identify its exact position. Its knowledge must therefore be represented using a belief state, which is a set of all possible current locations.

For example, the belief state may be {Pharmacy, Reception}. As the robot moves, this set changes according to the possible movement outcomes.

## B. Evaluation of Original Design (2 Marks)

The original BFS algorithm can still be used after the robot identifies its exact location. However, it cannot directly solve the new problem because the starting location is uncertain.

In the revised problem, a state is a belief state containing multiple possible locations rather than one individual location.


For k possible locations, the maximum number of non-empty belief states is:

2^k - 1

Therefore:

- k = 2: 3 possible belief states.
- k = 4: 15 possible belief states.
- k = 8: 255 possible belief states.

This exponential growth makes the original single-location search representation insufficient for uncertain starting positions.


## C. Adaptation or Redesign (2 Marks)

The revised strategy uses belief-state search and local sensing.

Without a local sensor, the robot maintains a set of possible locations and searches for a common movement plan that can reach the Pharmacy from all possible starting positions.

With a local sensor, the robot identifies its exact location. The belief state becomes a single location, after which the original BFS algorithm calculates a route to the Pharmacy.

The local sensing approach reduces uncertainty and simplifies route planning. Belief-state search may require examining up to 2^k possible states, while sensing reduces the navigation problem to ordinary graph search.

## D. Evidence-Based Defence (2 Marks)

An experiment was conducted using a simulated hospital graph containing eight locations. The experiment compared belief-state search without a local sensor and BFS navigation after local sensing.

### Experimental Results

| Possible locations (k) | Without sensor: belief states generated | Without sensor: plan length | With sensor: singleton states | With sensor: worst-case plan length |
|---|---:|---:|---:|---:|
| 2 | 3 | 1 | 2 | 1 |
| 4 | 10 | 2 | 4 | 2 |
| 8 | 63 | 5 | 8 | 5 |

The experiment shows that belief-state search generated 3, 10 and 63 unique belief states for k = 2, 4 and 8 respectively.

With local sensing, the robot identified one exact location from the possible starting locations and used BFS to calculate its route. The worst-case route length increased from one movement at k = 2 to five movements at k = 8.

### Final Recommendation

The recommended design is to use a local localisation sensor followed by BFS route planning. This approach is simpler and allows the robot to select a route based on its actual position.

Belief-state search remains useful when sensing is unavailable, but its search space can grow exponentially. Therefore, combining localisation sensing with BFS provides a practical solution for the hospital medicine-delivery robot.

### Experimental Assumption

The experiment uses an extended simulated graph with eight locations and a simplified movement-command model. The sensor is assumed to identify the robot's actual location accurately.
