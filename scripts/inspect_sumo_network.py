import os
import sys
import sumolib


# --------------------------------------------------
# SUMO configuration
# --------------------------------------------------

if "SUMO_HOME" not in os.environ:
    raise EnvironmentError(
        "SUMO_HOME is not set. Please check your SUMO installation."
    )

sys.path.append(os.path.join(os.environ["SUMO_HOME"], "tools"))


# --------------------------------------------------
# Load SUMO network
# --------------------------------------------------

network_file = "network/hadapsar.net.xml"

print("Loading SUMO network...")
print("File:", network_file)

net = sumolib.net.readNet(network_file)

print("Network loaded successfully!")


# --------------------------------------------------
# Basic network statistics
# --------------------------------------------------

nodes = net.getNodes()
edges = net.getEdges()
traffic_lights = net.getTrafficLights()

print("\n========== NETWORK SUMMARY ==========")

print("Total junctions :", len(nodes))
print("Total road edges:", len(edges))
print("Traffic lights  :", len(traffic_lights))


# --------------------------------------------------
# Lane statistics
# --------------------------------------------------

total_lanes = 0
total_length = 0.0
total_speed = 0.0

for edge in edges:

    lanes = edge.getLanes()

    total_lanes += len(lanes)
    total_length += edge.getLength()

    if len(lanes) > 0:
        total_speed += sum(
            lane.getSpeed() for lane in lanes
        ) / len(lanes)


print("\n========== ROAD STATISTICS ==========")

print("Total lanes:", total_lanes)

if len(edges) > 0:
    print(
        "Average lanes per edge:",
        round(total_lanes / len(edges), 2)
    )

    print(
        "Average road length:",
        round(total_length / len(edges), 2),
        "meters"
    )

    print(
        "Average lane speed:",
        round(total_speed / len(edges), 2),
        "m/s"
    )


# --------------------------------------------------
# Road type statistics
# --------------------------------------------------

road_types = {}

for edge in edges:

    road_type = edge.getType()

    if road_type == "":
        road_type = "unknown"

    road_types[road_type] = road_types.get(road_type, 0) + 1


print("\n========== ROAD TYPES ==========")

for road_type, count in sorted(
    road_types.items(),
    key=lambda item: item[1],
    reverse=True
):

    print(f"{road_type}: {count}")


# --------------------------------------------------
# Sample roads
# --------------------------------------------------

print("\n========== SAMPLE ROADS ==========")

for i, edge in enumerate(edges[:10]):

    lanes = edge.getLanes()

    print(f"\nRoad {i + 1}")

    print("Edge ID :", edge.getID())
    print("From    :", edge.getFromNode().getID())
    print("To      :", edge.getToNode().getID())
    print("Type    :", edge.getType())
    print("Length  :", round(edge.getLength(), 2), "m")
    print("Lanes   :", len(lanes))

    if lanes:
        print(
            "Speed   :",
            round(lanes[0].getSpeed(), 2),
            "m/s"
        )

print("\n====================================")
print("Network inspection completed!")
print("====================================")