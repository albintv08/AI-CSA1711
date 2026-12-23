
from graph import HospitalGraph
from collections import deque
import time


def build_hospital():
    hospital = HospitalGraph()

    hospital.add_corridor("Pharmacy", "Reception", 4)
    hospital.add_corridor("Pharmacy", "Lift", 3)
    hospital.add_corridor("Reception", "Ward A", 5)
    hospital.add_corridor("Lift", "Ward A", 2)
    hospital.add_corridor("Lift", "Ward B", 6)
    hospital.add_corridor("Ward A", "Ward B", 3)

    return hospital


def bfs(hospital, start, goal):
    queue = deque([[start]])
    visited = {start}
    nodes_expanded = 0
    successors_examined = 0

    while queue:
        path = queue.popleft()
        current = path[-1]

        if current == goal:
            return path, nodes_expanded, successors_examined

        nodes_expanded += 1

        for neighbor in hospital.get_neighbors(current):
            successors_examined += 1

            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(path + [neighbor])

    return None, nodes_expanded, successors_examined


def dfs(hospital, start, goal):
    visited = set()
    nodes_expanded = 0
    successors_examined = 0

    def search(current, path):
        nonlocal nodes_expanded, successors_examined

        visited.add(current)

        if current == goal:
            return path

        nodes_expanded += 1

        for neighbor in hospital.get_neighbors(current):
            successors_examined += 1

            if neighbor not in visited:
                result = search(neighbor, path + [neighbor])

                if result is not None:
                    return result

        return None

    path = search(start, [start])
    return path, nodes_expanded, successors_examined


def iddfs(hospital, start, goal, max_depth):
    nodes_expanded = 0
    successors_examined = 0

    def depth_limited_search(current, limit, path):
        nonlocal nodes_expanded, successors_examined

        if current == goal:
            return path

        if limit == 0:
            return None

        nodes_expanded += 1

        for neighbor in hospital.get_neighbors(current):
            successors_examined += 1

            if neighbor not in path:
                result = depth_limited_search(
                    neighbor, limit - 1, path + [neighbor]
                )

                if result is not None:
                    return result

        return None

    for depth in range(max_depth + 1):
        result = depth_limited_search(start, depth, [start])

        if result is not None:
            return result, nodes_expanded, successors_examined

    return None, nodes_expanded, successors_examined


def measure_algorithm(name, algorithm, hospital):
    start_time = time.perf_counter()

    if name == "IDDFS":
        path, expanded, examined = algorithm(
            hospital, "Pharmacy", "Ward B", 10
        )
    else:
        path, expanded, examined = algorithm(
            hospital, "Pharmacy", "Ward B"
        )

    elapsed_time = time.perf_counter() - start_time

    print(f"\nAlgorithm: {name}")
    print("Path:", path)
    print("Nodes expanded:", expanded)
    print("Successors examined:", examined)
    print(f"Execution time: {elapsed_time:.8f} seconds")


if __name__ == "__main__":
    hospital = build_hospital()

    print("TASK 3 - TIME AND SPACE COMPLEXITY ANALYSIS")
    print("Number of locations (V):", len(hospital.graph))

    edges = sum(
        len(neighbors) for neighbors in hospital.graph.values()
    ) // 2

    print("Number of corridors (E):", edges)

    measure_algorithm("BFS", bfs, hospital)
    measure_algorithm("DFS", dfs, hospital)
    measure_algorithm("IDDFS", iddfs, hospital)
