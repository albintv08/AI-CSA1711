
from collections import deque


def bfs_route(graph, start, goal):
    queue = deque([[start]])
    visited = {start}

    while queue:
        path = queue.popleft()
        current = path[-1]

        if current == goal:
            return path

        for neighbor in graph.get_neighbors(current):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(path + [neighbor])

    return None


if __name__ == "__main__":
    from belief_experiment import create_hospital

    hospital = create_hospital()

    locations = [
        "Reception",
        "Lift",
        "Ward A",
        "Ward B",
        "Junction C",
        "Junction D",
        "Junction E"
    ]

    print("BFS ROUTE PLANNER")
    print("Goal: Pharmacy")

    for location in locations:
        path = bfs_route(hospital, location, "Pharmacy")
        print(location, "->", path)

