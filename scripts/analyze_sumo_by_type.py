import sumolib


# --------------------------------------------------
# Load SUMO network
# --------------------------------------------------

network_file = "network/hadapsar.net.xml"

print("Loading SUMO network...")

net = sumolib.net.readNet(network_file)

print("Network loaded successfully!")


# --------------------------------------------------
# Collect statistics by road type
# --------------------------------------------------

road_data = {}


for edge in net.getEdges(withInternal=False):

    road_type = edge.getType()

    if not road_type:
        road_type = "unknown"

    lanes = edge.getLanes()

    if not lanes:
        continue

    speeds = [lane.getSpeed() for lane in lanes]

    length = edge.getLength()

    if road_type not in road_data:

        road_data[road_type] = {
            "edges": 0,
            "lanes": 0,
            "total_length": 0.0,
            "speeds": []
        }

    road_data[road_type]["edges"] += 1
    road_data[road_type]["lanes"] += len(lanes)
    road_data[road_type]["total_length"] += length
    road_data[road_type]["speeds"].extend(speeds)


# --------------------------------------------------
# Display results
# --------------------------------------------------

print("\n========== SUMO ROAD TYPE ANALYSIS ==========")

for road_type, data in sorted(
    road_data.items(),
    key=lambda item: item[1]["edges"],
    reverse=True
):

    edges = data["edges"]
    lanes = data["lanes"]
    total_length = data["total_length"]
    speeds = data["speeds"]

    average_speed = sum(speeds) / len(speeds)

    minimum_speed = min(speeds)

    maximum_speed = max(speeds)

    average_length = total_length / edges

    print(f"\nRoad Type: {road_type}")

    print("Edges          :", edges)
    print("Lanes          :", lanes)
    print(
        "Average lanes  :",
        round(lanes / edges, 2)
    )

    print(
        "Average length :",
        round(average_length, 2),
        "m"
    )

    print(
        "Average speed  :",
        round(average_speed, 2),
        "m/s",
        "(",
        round(average_speed * 3.6, 2),
        "km/h)"
    )

    print(
        "Minimum speed  :",
        round(minimum_speed, 2),
        "m/s"
    )

    print(
        "Maximum speed  :",
        round(maximum_speed, 2),
        "m/s"
    )


print("\n==============================================")
print("SUMO road-type analysis completed!")
print("==============================================")