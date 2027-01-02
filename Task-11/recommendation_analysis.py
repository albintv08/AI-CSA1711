from graph import HospitalGraph
from bfs import bfs
from dfs import dfs
from iddfs import iddfs
from ucs import ucs


hospital = HospitalGraph()

hospital.add_corridor("Pharmacy", "Reception", 4)
hospital.add_corridor("Pharmacy", "Lift", 3)
hospital.add_corridor("Reception", "Ward A", 5)
hospital.add_corridor("Lift", "Ward A", 2)
hospital.add_corridor("Lift", "Ward B", 6)
hospital.add_corridor("Ward A", "Ward B", 3)


def calculate_path_cost(path):
    if path is None:
        return None

    total_cost = 0

    for i in range(len(path) - 1):
        current = path[i]
        next_location = path[i + 1]
        total_cost += hospital.get_neighbors(current)[next_location]

    return total_cost


start = "Pharmacy"
goal = "Ward B"

algorithms = {
    "BFS": lambda: bfs(hospital, start, goal),
    "DFS": lambda: dfs(hospital, start, goal),
    "IDDFS": lambda: iddfs(hospital, start, goal, 10),
    "UCS": lambda: ucs(hospital, start, goal)
}

print("TASK 11 - FINAL SEARCH ALGORITHM RECOMMENDATION")
print("=" * 60)
print("Start:", start)
print("Goal:", goal)

for name, algorithm in algorithms.items():
    result = algorithm()

    path = result["path"]
    cost = calculate_path_cost(path)

    print("\nAlgorithm:", name)
    print("Path:", path)
    print("Total travel time:", cost, "seconds")
    print("Nodes expanded:", result["nodes_expanded"])
    print("Successors examined:", result["successors_examined"])

print("\nFINAL RECOMMENDATION")
print("Uniform Cost Search (UCS)")
print("Reason: It finds the minimum-cost route using corridor travel times.")