
# Task 5 - Asymptotic Analysis

## 1. Aim

To analyse the asymptotic time and space complexity of Breadth-First Search (BFS), Depth-First Search (DFS), and Iterative Deepening Depth-First Search (IDDFS) used by a hospital medicine-delivery robot.

## 2. Hospital Graph Details

- Vertices (V): 5
- Edges (E): 6
- Starting location: Pharmacy
- Goal location: Ward B

The graph contains Pharmacy, Reception, Lift, Ward A and Ward B.

## 3. Asymptotic Notations

- **Big O (O):** Represents an upper bound on the growth of an algorithm's running time.
- **Big Omega (Ω):** Represents a lower bound.
- **Big Theta (Θ):** Represents a tight bound when the upper and lower bounds match asymptotically.

## 4. BFS Analysis

BFS explores the graph level by level using a queue.

- Best case: Ω(1), when the starting location is the goal.
- Worst case: O(V + E) for a complete traversal using an adjacency list.
- Full traversal: Θ(V + E).
- Standard auxiliary space: O(V).

## 5. DFS Analysis

DFS explores one branch deeply before backtracking. It uses a stack or recursion.

- Best case: Ω(1), when the starting location is the goal.
- Worst case: O(V + E) for a complete traversal using an adjacency list.
- Full traversal: Θ(V + E).
- Standard auxiliary space: O(V).

## 6. IDDFS Analysis

IDDFS repeatedly performs depth-limited DFS with increasing depth limits.

Let:
- b = branching factor
- d = depth of the shallowest goal

Its conventional search-tree complexity is:

- Time complexity: O(b^d)
- Space complexity: O(b × d)
- Best case: Ω(1), when the goal is at the starting location.

## 7. Implementation-Specific Considerations

The BFS and DFS implementations copy the complete path when adding a new location. This can increase time and path-storage requirements compared with standard graph-search implementations.

The IDDFS implementation also copies paths and checks whether a neighbour is already present in the current path. These operations add overhead.

Therefore, the standard textbook complexity bounds should be distinguished from the additional costs of the actual implementation.

## 8. Complexity Comparison

| Algorithm | Standard Time Complexity | Standard Auxiliary Space |
|---|---|---|
| BFS | O(V + E) | O(V) |
| DFS | O(V + E) | O(V) |
| IDDFS | O(b^d) | O(b × d) |

## 9. Program Output

```text
TASK 5 - ASYMPTOTIC ANALYSIS
=================================================================

Hospital Graph Parameters
Vertices (V): 5
Edges (E): 6
Starting location: Pharmacy
Search algorithms: BFS, DFS and IDDFS

1. BREADTH-FIRST SEARCH (BFS)
Best-case: Omega(1)
Worst-case: O(V + E) for standard adjacency-list BFS
Full traversal: Theta(V + E)
Standard auxiliary space: O(V)

2. DEPTH-FIRST SEARCH (DFS)
Best-case: Omega(1)
Worst-case: O(V + E) for standard adjacency-list DFS
Full traversal: Theta(V + E)
Standard auxiliary space: O(V)

3. ITERATIVE DEEPENING DFS (IDDFS)
Search-tree time: O(b^d)
Search-tree space: O(b * d)
Best-case: Omega(1)
Worst-case: O(b^d)

4. IMPLEMENTATION-SPECIFIC CONSIDERATIONS
BFS and DFS copy complete paths when adding a location.
This can increase time and path-storage requirements.
IDDFS also copies paths and checks membership in each path.
Therefore, actual implementation costs can exceed
the standard textbook auxiliary-space bounds.

5. ASYMPTOTIC NOTATION
Big O (O): Upper bound
Big Omega (Omega): Lower bound
Big Theta (Theta): Tight bound

=================================================================
ASYMPTOTIC ANALYSIS COMPLETED
```

## 10. Result

The asymptotic analysis of BFS, DFS and IDDFS was successfully presented. The standard complexity bounds and implementation-specific overheads were identified.

## 11. Files Submitted

- `asymptotic_analysis.py`
- `README.md`
- `Task_5_Report.md`
