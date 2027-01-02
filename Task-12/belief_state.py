
from graph import HospitalGraph


class BeliefStateRobot:
    def __init__(self, graph, possible_locations):
        self.graph = graph
        self.belief_state = set(possible_locations)
        self.goal = "Pharmacy"

    def move_belief_state(self):
        new_belief = set()

        for location in self.belief_state:
            for neighbor in self.graph.get_neighbors(location):
                new_belief.add(neighbor)

        self.belief_state = new_belief

    def sense_location(self, actual_location):
        self.belief_state = {actual_location}

    def is_goal_reached(self):
        return self.belief_state == {self.goal}

    def display_state(self):
        print("Possible locations:", sorted(self.belief_state))
        print("Number of possible locations:", len(self.belief_state))


if __name__ == "__main__":
    hospital = HospitalGraph()

    hospital.add_corridor("Pharmacy", "Reception", 4)
    hospital.add_corridor("Pharmacy", "Lift", 3)
    hospital.add_corridor("Reception", "Ward A", 5)
    hospital.add_corridor("Lift", "Ward A", 2)
    hospital.add_corridor("Lift", "Ward B", 6)
    hospital.add_corridor("Ward A", "Ward B", 3)

    possible_locations = {"Pharmacy", "Reception"}

    robot = BeliefStateRobot(hospital, possible_locations)

    print("TASK 12 - BELIEF STATE DEMONSTRATION")
    print("Goal:", robot.goal)

    print("\nInitial belief state:")
    robot.display_state()

    print("\nAfter one uncertain movement:")
    robot.move_belief_state()
    robot.display_state()

    print("\nAfter successful localisation sensing:")
    robot.sense_location("Lift")
    robot.display_state()
