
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


hospital = create_hospital()

start = "Pharmacy"
goal = "Ward B"

algorithms = {
    "BFS": bfs,
    "DFS": dfs,
    "IDDFS": lambda h, s, g: iddfs(h, s, g, 10)
}

print("\nHOSPITAL ROBOT SEARCH COMPARISON")
print("-" * 65)

for name, algorithm in algorithms.items():

    result = algorithm(hospital, start, goal)

    print(f"\nAlgorithm: {name}")
    print("Path:", result["path"])
    print("Nodes expanded:", result["nodes_expanded"])
    print("Successors examined:", result["successors_examined"])
