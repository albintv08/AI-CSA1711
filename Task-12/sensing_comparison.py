
from collections import deque

from belief_experiment import create_hospital
from bfs_planner import bfs_route


def belief_state_search(hospital, initial_belief):
    start = frozenset(initial_belief)
    goal = frozenset(["Pharmacy"])

    queue = deque([(start, [])])
    visited = {start}

    while queue:
        belief, plan = queue.popleft()

        if belief == goal:
            return len(visited), plan

        for destination in hospital.graph:
            new_belief = set()

            for location in belief:
                if location == "Pharmacy":
                    new_belief.add("Pharmacy")
                elif destination == location:
                    new_belief.add(destination)
                elif destination in hospital.get_neighbors(location):
                    new_belief.add(destination)
                else:
                    new_belief.add(location)

            new_belief = frozenset(new_belief)

            if new_belief not in visited:
                visited.add(new_belief)
                queue.append((new_belief, plan + [destination]))

    return len(visited), None


def sensor_experiment(hospital, possible_locations):
    results = []

    for location in possible_locations:
        route = bfs_route(hospital, location, "Pharmacy")
        results.append((location, route, len(route) - 1))

    worst_case = max(results, key=lambda result: result[2])

    return results, worst_case


if __name__ == "__main__":
    hospital = create_hospital()

    locations = [
        "Pharmacy",
        "Reception",
        "Lift",
        "Ward A",
        "Ward B",
        "Junction C",
        "Junction D",
        "Junction E"
    ]

    print("TASK 12 - BELIEF STATE EXPERIMENT")
    print("Goal: Pharmacy")

    for k in [2, 4, 8]:
        possible_locations = locations[:k]

        print("\n" + "=" * 55)
        print("UNCERTAINTY LEVEL k =", k)
        print("=" * 55)

        print("\nWITHOUT LOCAL SENSOR")

        generated, plan = belief_state_search(
            hospital, possible_locations
        )

        print("Initial belief:", possible_locations)
        print("Belief states generated:", generated)
        print("Common plan:", plan)
        
        if plan is not None:
            print("Plan length:", len(plan))
        else:
            print("Plan length: No guaranteed plan")

        print("\nWITH LOCAL SENSOR")

        results, worst_case = sensor_experiment(
            hospital, possible_locations
        )

        print("Possible singleton belief states:", len(results))

        for location, route, length in results:
            print(location, "->", route, "| Length:", length)

        print("Worst-case starting location:", worst_case[0])
        print("Worst-case plan length:", worst_case[2])
