
# Task 6 - Formulate Recurrence Relation

## Subject
Artificial Intelligence (CSA17)

## Objective
To formulate a recurrence relation for the recursive Depth-Limited Search algorithm used by the hospital medicine-delivery robot.

## Algorithm
Recursive Depth-Limited Search (DLS).

## Recurrence Relation

T(l) = bT(l - 1) + c

Base case:

T(0) = c0

Where:
- T(l) = Time required at remaining depth l.
- b = Branching factor.
- c = Constant processing time.
- c0 = Base-case processing time.
- l = Remaining depth limit.

## Expansion

T(l) = b[bT(l - 2) + c] + c

T(l) = b^2T(l - 2) + bc + c

## Complexity
Worst-case time complexity: O(b^l).

## Files
- `recurrence_analysis.py` - Python program.
- `Task_6_Report.md` - Detailed report.

## How to Run

```bash
python "Task-6/recurrence_analysis.py"
```

## Result
The recurrence relation, base case, expansion and worst-case complexity were successfully formulated.
