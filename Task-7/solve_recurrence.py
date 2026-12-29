
def display_recurrence_solution():
    print("TASK 7 - SOLVE RECURRENCE RELATION")
    print("=" * 65)

    print("\n1. GIVEN RECURRENCE")
    print("T(l) = b * T(l - 1) + c")
    print("Base case: T(0) = c0")

    print("\n2. EXPANSION METHOD")
    print("T(l) = b * T(l - 1) + c")
    print("T(l) = b^2 * T(l - 2) + b*c + c")
    print("T(l) = b^3 * T(l - 3) + b^2*c + b*c + c")

    print("\n3. GENERAL SOLUTION")
    print("T(l) = b^l * T(0) + c * (1 + b + b^2 + ... + b^(l-1))")

    print("\n4. CLOSED-FORM SOLUTION FOR b > 1")
    print("T(l) = c0 * b^l + c * (b^l - 1) / (b - 1)")

    print("\n5. ASYMPTOTIC COMPLEXITY")
    print("Worst-case time complexity: O(b^l)")
    print("The running time grows exponentially with depth l.")

    print("\n6. SPECIAL CASE: b = 1")
    print("T(l) = c0 + c*l")
    print("Time complexity: Theta(l)")

    print("\n" + "=" * 65)
    print("RECURRENCE RELATION SOLVED")


if __name__ == "__main__":
    display_recurrence_solution()
