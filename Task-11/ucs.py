
import heapq


def ucs(hospital, start, goal):
    priority_queue = [(0, start, [start])]
    visited = set()

    nodes_expanded = 0
    successors_examined = 0

    while priority_queue:
        cost, current, path = heapq.heappop(priority_queue)

        if current in visited:
            continue

        visited.add(current)

        if current == goal:
            return {
                "path": path,
                "cost": cost,
                "nodes_expanded": nodes_expanded,
                "successors_examined": successors_examined
            }

        nodes_expanded += 1

        for neighbor, weight in hospital.get_neighbors(current).items():
            successors_examined += 1

            if neighbor not in visited:
                heapq.heappush(
                    priority_queue,
                    (cost + weight, neighbor, path + [neighbor])
                )

    return {
        "path": None,
        "cost": None,
        "nodes_expanded": nodes_expanded,
        "successors_examined": successors_examined
    }
