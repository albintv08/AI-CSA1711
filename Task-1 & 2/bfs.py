
from collections import deque
from graph import HospitalGraph


def bfs(hospital, start, goal):

    queue = deque([[start]])
    visited = {start}

    nodes_expanded = 0
    successors_examined = 0

    while queue:

        path = queue.popleft()
        current = path[-1]

        if current == goal:
            return {
                "path": path,
                "nodes_expanded": nodes_expanded,
                "successors_examined": successors_examined
            }

        nodes_expanded += 1

        for neighbor in hospital.get_neighbors(current):

            successors_examined += 1

            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(path + [neighbor])

    return {
        "path": None,
        "nodes_expanded": nodes_expanded,
        "successors_examined": successors_examined
    }


if __name__ == "__main__":

    hospital = HospitalGraph()

    hospital.add_corridor("Pharmacy", "Reception", 4)
    hospital.add_corridor("Pharmacy", "Lift", 3)
    hospital.add_corridor("Reception", "Ward A", 5)
    hospital.add_corridor("Lift", "Ward A", 2)
    hospital.add_corridor("Lift", "Ward B", 6)
    hospital.add_corridor("Ward A", "Ward B", 3)

    result = bfs(hospital, "Pharmacy", "Ward B")

    print("BFS RESULT")
    print("Path:", result["path"])
    print("Nodes expanded:", result["nodes_expanded"])
    print("Successors examined:", result["successors_examined"])
