
# Task 7 - Solve Recurrence Relation

## 1. Aim

To solve the recurrence relation formulated for the recursive Depth-Limited Search algorithm used by the hospital medicine-delivery robot.

## 2. Introduction

A recurrence relation represents the running time of a recursive algorithm in terms of smaller subproblems. In this task, the recurrence relation from Task 6 is solved using the expansion method.

## 3. Given Recurrence Relation

The recurrence relation is:

T(l) = bT(l - 1) + c

Base case:

T(0) = c0

Where:

- T(l) = Running time at remaining depth l.
- b = Branching factor.
- c = Constant processing time.
- c0 = Base-case processing time.
- l = Search depth limit.

## 4. Solving Using the Expansion Method

Starting with:

T(l) = bT(l - 1) + c

First expansion:

T(l) = b[bT(l - 2) + c] + c

T(l) = b^2T(l - 2) + bc + c

Second expansion:

T(l) = b^3T(l - 3) + b^2c + bc + c

Continuing this process until the base case:

T(l) = b^lT(0) + c(1 + b + b^2 + ... + b^(l-1))

## 5. Closed-Form Solution

Using the base case T(0) = c0:

T(l) = b^l*c0 + c(1 + b + b^2 + ... + b^(l-1))

For b greater than 1, the geometric series is:

1 + b + b^2 + ... + b^(l-1) = (b^l - 1)/(b - 1)

Therefore, the closed-form solution is:

T(l) = c0*b^l + c(b^l - 1)/(b - 1)

## 6. Asymptotic Complexity

For a branching factor b greater than 1, the exponential term dominates as l increases.

Worst-case time complexity = O(b^l)

The running time grows exponentially with the search depth.

### Special Case: b = 1

When the branching factor equals 1:

T(l) = T(l - 1) + c

Solving gives:

T(l) = c0 + cl

Therefore, the time complexity is Theta(l).

## 7. Program Output

```text
TASK 7 - SOLVE RECURRENCE RELATION
=================================================================

1. GIVEN RECURRENCE
T(l) = b * T(l - 1) + c
Base case: T(0) = c0

2. EXPANSION METHOD
T(l) = b * T(l - 1) + c
T(l) = b^2 * T(l - 2) + b*c + c
T(l) = b^3 * T(l - 3) + b^2*c + b*c + c

3. GENERAL SOLUTION
T(l) = b^l * T(0) + c * (1 + b + b^2 + ... + b^(l-1))

4. CLOSED-FORM SOLUTION FOR b > 1
T(l) = c0 * b^l + c * (b^l - 1) / (b - 1)

5. ASYMPTOTIC COMPLEXITY
Worst-case time complexity: O(b^l)
The running time grows exponentially with depth l.

6. SPECIAL CASE: b = 1
T(l) = c0 + c*l
Time complexity: Theta(l)

=================================================================
RECURRENCE RELATION SOLVED
```

## 8. Result

The recurrence relation was successfully solved using the expansion method. The closed-form solution and worst-case time complexity were derived. The special case where the branching factor equals one was also analysed.

## 9. Files Submitted

- solve_recurrence.py
- README.md
- Task_7_Report.md
