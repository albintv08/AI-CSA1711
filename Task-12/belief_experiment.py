
from graph import HospitalGraph


def create_hospital():
    hospital = HospitalGraph()

    corridors = [
        ("Pharmacy", "Reception", 4),
        ("Pharmacy", "Lift", 3),
        ("Reception", "Ward A", 5),
        ("Lift", "Ward A", 2),
        ("Lift", "Ward B", 6),
        ("Ward A", "Ward B", 3),
        ("Ward B", "Junction C", 4),
        ("Junction C", "Junction D", 3),
        ("Junction D", "Junction E", 2)
    ]

    for location1, location2, travel_time in corridors:
        hospital.add_corridor(location1, location2, travel_time)

    return hospital


if __name__ == "__main__":
    hospital = create_hospital()

    print("TASK 12 - EXPANDED HOSPITAL GRAPH")
    print("Total locations:", len(hospital.graph))
    print("\nHospital connections:")

    hospital.display_graph()
