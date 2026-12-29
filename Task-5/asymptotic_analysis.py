
def display_asymptotic_analysis():
    print("TASK 5 - ASYMPTOTIC ANALYSIS")
    print("=" * 65)

    print("\nHospital Graph Parameters")
    print("Vertices (V): 5")
    print("Edges (E): 6")
    print("Starting location: Pharmacy")
    print("Search algorithms: BFS, DFS and IDDFS")

    print("\n1. BREADTH-FIRST SEARCH (BFS)")
    print("Best-case: Omega(1)")
    print("Worst-case: O(V + E) for standard adjacency-list BFS")
    print("Full traversal: Theta(V + E)")
    print("Standard auxiliary space: O(V)")

    print("\n2. DEPTH-FIRST SEARCH (DFS)")
    print("Best-case: Omega(1)")
    print("Worst-case: O(V + E) for standard adjacency-list DFS")
    print("Full traversal: Theta(V + E)")
    print("Standard auxiliary space: O(V)")

    print("\n3. ITERATIVE DEEPENING DFS (IDDFS)")
    print("Search-tree time: O(b^d)")
    print("Search-tree space: O(b * d)")
    print("Best-case: Omega(1)")
    print("Worst-case: O(b^d)")

    print("\n4. IMPLEMENTATION-SPECIFIC CONSIDERATIONS")
    print("BFS and DFS copy complete paths when adding a location.")
    print("This can increase time and path-storage requirements.")
    print("IDDFS also copies paths and checks membership in each path.")
    print("Therefore, actual implementation costs can exceed")
    print("the standard textbook auxiliary-space bounds.")

    print("\n5. ASYMPTOTIC NOTATION")
    print("Big O (O): Upper bound")
    print("Big Omega (Omega): Lower bound")
    print("Big Theta (Theta): Tight bound")

    print("\n" + "=" * 65)
    print("ASYMPTOTIC ANALYSIS COMPLETED")


if __name__ == "__main__":
    display_asymptotic_analysis()
