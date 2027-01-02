
class HospitalGraph:

    def __init__(self):
        # Dictionary to store hospital locations
        self.graph = {}

    def add_location(self, location):
        if location not in self.graph:
            self.graph[location] = {}

    def add_corridor(self, location1, location2, travel_time):
        # Add locations
        self.add_location(location1)
        self.add_location(location2)

        # Create a two-way connection
        self.graph[location1][location2] = travel_time
        self.graph[location2][location1] = travel_time

    def get_neighbors(self, location):
        return self.graph.get(location, {})

    def display_graph(self):
        for location, neighbors in self.graph.items():
            print(f"{location} -> {neighbors}")


# Create hospital environment
if __name__ == "__main__":

    hospital = HospitalGraph()

    hospital.add_corridor("Pharmacy", "Reception", 4)
    hospital.add_corridor("Pharmacy", "Lift", 3)
    hospital.add_corridor("Reception", "Ward A", 5)
    hospital.add_corridor("Lift", "Ward A", 2)
    hospital.add_corridor("Lift", "Ward B", 6)
    hospital.add_corridor("Ward A", "Ward B", 3)

    print("HOSPITAL MAP")
    hospital.display_graph()
