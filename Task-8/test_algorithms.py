
import time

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


def run_test_case(hospital, test_name, start, goal):
    print("\n" + "=" * 65)
    print(test_name)
    print("=" * 65)

    algorithms = {
        "BFS": lambda: bfs(hospital, start, goal),
        "DFS": lambda: dfs(hospital, start, goal),
        "IDDFS": lambda: iddfs(hospital, start, goal, 10)
    }

    for name, algorithm in algorithms.items():
        start_time = time.perf_counter()
        result = algorithm()
        end_time = time.perf_counter()

        print(f"\nAlgorithm: {name}")
        print("Path:", result["path"])
        print("Nodes expanded:", result["nodes_expanded"])
        print("Successors examined:", result["successors_examined"])
        print(f"Execution time: {end_time - start_time:.8f} seconds")


def main():
    hospital = create_hospital()

    print("TASK 8 - IMPLEMENT AND TEST SEARCH ALGORITHMS")
    print("Hospital locations:", len(hospital.graph))
    print(
        "Corridors:",
        sum(len(neighbors) for neighbors in hospital.graph.values()) // 2
    )

    run_test_case(
        hospital,
        "TEST CASE 1 - NORMAL SEARCH",
        "Pharmacy",
        "Ward B"
    )

    run_test_case(
        hospital,
        "TEST CASE 2 - START IS THE GOAL",
        "Pharmacy",
        "Pharmacy"
    )

    run_test_case(
        hospital,
        "TEST CASE 3 - GOAL DOES NOT EXIST",
        "Pharmacy",
        "Unknown Location"
    )

    print("\n" + "=" * 65)
    print("ALL TEST CASES COMPLETED")


if __name__ == "__main__":
    main()
