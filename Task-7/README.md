
# Task 7 - Solve Recurrence Relation

## Subject
Artificial Intelligence (CSA17)

## Objective
To solve the recurrence relation formulated for recursive Depth-Limited Search using the expansion method.

## Given Recurrence

T(l) = bT(l - 1) + c

Base case:

T(0) = c0

## Expansion

T(l) = bT(l - 1) + c

T(l) = b^2T(l - 2) + bc + c

T(l) = b^3T(l - 3) + b^2c + bc + c

## Closed-Form Solution

For b > 1:

T(l) = c0 * b^l + c * (b^l - 1) / (b - 1)

## Complexity

- For b > 1: O(b^l)
- Special case b = 1: Theta(l)

## Files
- `solve_recurrence.py` - Python program.
- `Task_7_Report.md` - Detailed report.

## How to Run

```bash
python "Task-7/solve_recurrence.py"
```

## Result
The recurrence relation was solved using the expansion method, and its closed-form solution and time complexity were derived.

