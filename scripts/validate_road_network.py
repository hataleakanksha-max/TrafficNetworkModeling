import sumolib


# --------------------------------------------------
# Load road-only network
# --------------------------------------------------

network_file = "network/hadapsar_road.net.xml"

print("Loading road-only SUMO network...")
print("File:", network_file)

net = sumolib.net.readNet(network_file)

print("Network loaded successfully!")


# --------------------------------------------------
# Basic statistics
# --------------------------------------------------

edges = net.getEdges(withInternal=False)
nodes = net.getNodes()
traffic_lights = net.getTrafficLights()


print("\n========== ROAD NETWORK SUMMARY ==========")

print("Junctions     :", len(nodes))
print("Road edges    :", len(edges))
print("Traffic lights:", len(traffic_lights))


# --------------------------------------------------
# Lane statistics
# --------------------------------------------------

total_lanes = 0

for edge in edges:
    total_lanes += len(edge.getLanes())


print("Total lanes   :", total_lanes)


# --------------------------------------------------
# Road type statistics
# --------------------------------------------------

road_types = {}

for edge in edges:

    road_type = edge.getType()

    if not road_type:
        road_type = "unknown"

    road_types[road_type] = (
        road_types.get(road_type, 0) + 1
    )


print("\n========== ROAD TYPES ==========")

for road_type, count in sorted(
    road_types.items(),
    key=lambda item: item[1],
    reverse=True
):

    print(f"{road_type}: {count}")


# --------------------------------------------------
# Check unwanted road types
# --------------------------------------------------

unwanted_types = {
    "highway.footway",
    "railway.rail"
}

found_unwanted = []

for edge in edges:

    if edge.getType() in unwanted_types:

        found_unwanted.append(
            (edge.getID(), edge.getType())
        )


print("\n========== NON-ROAD CHECK ==========")

if found_unwanted:

    print("WARNING: unwanted types still exist!")

    for edge_id, road_type in found_unwanted[:20]:

        print(
            "Edge:",
            edge_id,
            "| Type:",
            road_type
        )

else:

    print("PASS: No footway or railway edges found.")


# --------------------------------------------------
# Vehicle accessibility
# --------------------------------------------------

vehicle_classes = [
    "passenger",
    "motorcycle",
    "bus",
    "truck"
]


print("\n========== VEHICLE ACCESSIBILITY ==========")

for vehicle_class in vehicle_classes:

    usable_edges = 0

    for edge in edges:

        if edge.allows(vehicle_class):

            usable_edges += 1

    print(
        f"{vehicle_class:12s}: "
        f"{usable_edges} usable edges"
    )


# --------------------------------------------------
# Completion
# --------------------------------------------------

print("\n==========================================")
print("Road network validation completed!")
print("==========================================")