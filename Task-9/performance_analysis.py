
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


def measure_performance(algorithm, hospital, start, goal):
    start_time = time.perf_counter()

    result = algorithm(hospital, start, goal)

    end_time = time.perf_counter()

    execution_time = end_time - start_time

    return result, execution_time


def main():
    hospital = create_hospital()

    algorithms = {
        "BFS": bfs,
        "DFS": dfs,
        "IDDFS": lambda h, s, g: iddfs(h, s, g, 10)
    }

    test_cases = [
        ("Normal Search", "Pharmacy", "Ward B"),
        ("Start Is Goal", "Pharmacy", "Pharmacy"),
        ("Goal Does Not Exist", "Pharmacy", "Unknown Location")
    ]

    print("TASK 9 - EXPERIMENTAL PERFORMANCE ANALYSIS")
    print("=" * 75)
    print("Hospital locations:", len(hospital.graph))
    print(
        "Hospital corridors:",
        sum(len(n) for n in hospital.graph.values()) // 2
    )

    for test_name, start, goal in test_cases:
        print("\nTest Case:", test_name)
        print("Start:", start)
        print("Goal:", goal)
        print("-" * 75)

        for name, algorithm in algorithms.items():
            result, execution_time = measure_performance(
                algorithm, hospital, start, goal
            )

            path = result["path"]
            path_edges = len(path) - 1 if path else None

            print(f"\nAlgorithm: {name}")
            print("Path:", path)
            print("Path edges:", path_edges)
            print("Nodes expanded:", result["nodes_expanded"])
            print("Successors examined:", result["successors_examined"])
            print(f"Execution time: {execution_time:.8f} seconds")

    print("\n" + "=" * 75)
    print("EXPERIMENTAL PERFORMANCE RECORDING COMPLETED")


if __name__ == "__main__":
    main()
