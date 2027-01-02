
from graph import HospitalGraph


def iddfs(hospital, start, goal, max_depth):

    nodes_expanded = 0
    successors_examined = 0

    def depth_limited_search(current, goal, limit, path):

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
                    neighbor,
                    goal,
                    limit - 1,
                    path + [neighbor]
                )

                if result is not None:
                    return result

        return None

    for depth in range(max_depth + 1):

        result = depth_limited_search(
            start,
            goal,
            depth,
            [start]
        )

        if result is not None:
            return {
                "path": result,
                "nodes_expanded": nodes_expanded,
                "successors_examined": successors_examined
            }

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

    result = iddfs(hospital, "Pharmacy", "Ward B", 10)

    print("IDDFS RESULT")
    print("Path:", result["path"])
    print("Nodes expanded:", result["nodes_expanded"])
    print("Successors examined:", result["successors_examined"])
