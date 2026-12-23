
from collections import deque
from graph import HospitalGraph
from time import perf_counter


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


def run_case(case_name, goal):
    hospital = build_hospital()
    start = "Pharmacy"
    max_depth = len(hospital.graph) - 1

    algorithms = {
        "BFS": lambda: bfs(hospital, start, goal),
        "DFS": lambda: dfs(hospital, start, goal),
        "IDDFS": lambda: iddfs(hospital, start, goal, max_depth)
    }

    print("\n" + "=" * 65)
    print(f"{case_name} CASE - Goal: {goal}")
    print("=" * 65)

    for name, algorithm in algorithms.items():
        start_time = perf_counter()
        path, nodes, successors = algorithm()
        elapsed_time = perf_counter() - start_time

        print(f"\nAlgorithm: {name}")
        print(f"Path: {path}")
        print(f"Nodes expanded: {nodes}")
        print(f"Successors examined: {successors}")
        print(f"Execution time: {elapsed_time:.8f} seconds")


if __name__ == "__main__":
    print("TASK 4 - BEST, AVERAGE AND WORST-CASE ANALYSIS")

    run_case("BEST", "Pharmacy")
    run_case("AVERAGE-LIKE", "Ward A")
    run_case("WORST-LIKE", "Ward B")
