
from graph import HospitalGraph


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

    return {
        "path": path,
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

    result = dfs(hospital, "Pharmacy", "Ward B")

    print("DFS RESULT")
    print("Path:", result["path"])
    print("Nodes expanded:", result["nodes_expanded"])
    print("Successors examined:", result["successors_examined"])
