
from graph import HospitalGraph
from bfs import bfs
from dfs import dfs
from iddfs import iddfs


def create_hospital():
    hospital = HospitalGraph()

    hospital.add_corridor("Pharmacy", "Reception", 4)
    hospital.add_corridor("Pharmacy", "Lift", 3)
    hospital.add_corridor("Reception", "Ward A", 5)
    hospital.add_corridor("Lift", "Ward A", 2)
    hospital.add_corridor("Lift", "Ward B", 6)
    hospital.add_corridor("Ward A", "Ward B", 3)

    return hospital


def main():
    hospital = create_hospital()

    algorithms = {
        "BFS": bfs,
        "DFS": dfs,
        "IDDFS": lambda h, s, g: iddfs(h, s, g, 10)
    }

    print("TASK 10 - THEORY VS EXPERIMENTAL COMPARISON")
    print("=" * 75)

    print("\nTHEORETICAL COMPLEXITY")
    print("-" * 75)
    print("BFS   : Time O(V + E), Space O(V)")
    print("DFS   : Time O(V + E), Space O(V)")
    print("IDDFS : Time O(b^d), Space O(bd)")

    print("\nEXPERIMENTAL RESULTS")
    print("-" * 75)

    for name, algorithm in algorithms.items():
        result = algorithm(hospital, "Pharmacy", "Ward B")

        print(f"\nAlgorithm: {name}")
        print("Path:", result["path"])
        print("Nodes expanded:", result["nodes_expanded"])
        print("Successors examined:", result["successors_examined"])

    print("\nHOSPITAL GRAPH")
    print("Vertices (V):", len(hospital.graph))
    print(
        "Edges (E):",
        sum(len(n) for n in hospital.graph.values()) // 2
    )

    print("\nCOMPARISON SUMMARY")
    print("-" * 75)
    print("BFS: Found a shortest path in number of edges.")
    print("DFS: Found a longer path due to exploration order.")
    print("IDDFS: Found a shortest path in number of edges.")
    print("IDDFS may repeat work across depth limits.")
    print("Experimental results depend on graph structure and implementation.")

    print("\nTHEORY VS EXPERIMENT COMPARISON COMPLETED")


if __name__ == "__main__":
    main()
