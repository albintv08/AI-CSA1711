
def display_recurrence_analysis():
    print("TASK 6 - FORMULATE RECURRENCE RELATION")
    print("=" * 60)

    print("\nAlgorithm: Recursive Depth-Limited DFS")
    print("Purpose: Hospital medicine-delivery robot search")

    print("\n1. PARAMETERS")
    print("T(l) = Time required at remaining depth l")
    print("b = Branching factor")
    print("c = Constant processing time")
    print("c0 = Base-case processing time")

    print("\n2. RECURRENCE RELATION")
    print("T(l) = b * T(l - 1) + c")

    print("\n3. BASE CASE")
    print("T(0) = c0")

    print("\n4. EXPANSION")
    print("T(l) = b * [b * T(l - 2) + c] + c")
    print("T(l) = b^2 * T(l - 2) + b*c + c")

    print("\n5. WORST-CASE INTERPRETATION")
    print("Each location may generate up to b successors.")
    print("The search can continue up to depth l.")
    print("The recurrence models the worst-case search work.")

    print("\n6. COMPLEXITY")
    print("Worst-case time: O(b^l)")
    print("Here, l represents the depth limit.")

    print("\n" + "=" * 60)
    print("RECURRENCE RELATION FORMULATED")


if __name__ == "__main__":
    display_recurrence_analysis()
