import random
import sumolib

NETWORK_FILE = "network/hadapsar_final.net.xml"
OUTPUT_FILE = "data/traffic/test_trips.xml"

random.seed(42)

print("Loading SUMO network...")

net = sumolib.net.readNet(NETWORK_FILE)

# Get edges that can be used by passenger vehicles.
# This common set is suitable for our first technical test.
edges = []

for edge in net.getEdges():
    if edge.allows("passenger"):
        edges.append(edge)

print("Passenger-accessible edges:", len(edges))

if len(edges) < 20:
    raise RuntimeError("Not enough usable edges found.")

vehicle_types = [
    ("motorcycle", 4),
    ("auto", 4),
    ("car", 6),
    ("bus", 3),
    ("truck", 3),
]

trips = []

trip_number = 1
depart_time = 0

for vehicle_type, count in vehicle_types:

    for _ in range(count):

        while True:

            origin = random.choice(edges)
            destination = random.choice(edges)

            if origin.getID() != destination.getID():
                break

        trip_id = f"test_{vehicle_type}_{trip_number:02d}"

        trips.append(
            (
                trip_id,
                vehicle_type,
                depart_time,
                origin.getID(),
                destination.getID()
            )
        )

        trip_number += 1
        depart_time += 20


with open(OUTPUT_FILE, "w", encoding="utf-8") as f:

    f.write('<?xml version="1.0" encoding="UTF-8"?>\n\n')
    f.write("<routes>\n\n")

    for trip_id, vehicle_type, depart, origin, destination in trips:

        f.write(
            f'    <trip id="{trip_id}" '
            f'type="{vehicle_type}" '
            f'depart="{depart}" '
            f'from="{origin}" '
            f'to="{destination}"/>\n'
        )

    f.write("\n</routes>\n")


print("Test trips generated successfully!")
print("Total trips:", len(trips))
print("Saved to:", OUTPUT_FILE)