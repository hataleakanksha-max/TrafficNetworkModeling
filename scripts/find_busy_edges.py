import xml.etree.ElementTree as ET
from collections import Counter
import sumolib

NETWORK = "network/hadapsar_final.net.xml"
ROUTES = "data/traffic/mixed_routes.rou.xml"

print("Loading network...")
net = sumolib.net.readNet(NETWORK)

print("Loading routes...")
tree = ET.parse(ROUTES)
root = tree.getroot()

edge_usage = Counter()

# Look inside every vehicle for its route
for vehicle in root.findall("vehicle"):

    route = vehicle.find("route")

    if route is None:
        continue

    edges = route.get("edges", "").split()

    for edge_id in edges:
        edge_usage[edge_id] += 1


print()
print("=" * 85)
print("              BUSIEST MULTI-LANE ROAD EDGES")
print("=" * 85)

results = []

for edge_id, usage in edge_usage.items():

    # Ignore SUMO internal junction edges
    if edge_id.startswith(":"):
        continue

    try:
        edge = net.getEdge(edge_id)
    except:
        continue

    lanes = edge.getLaneNumber()
    length = edge.getLength()
    road_type = edge.getType()

    # Only consider multi-lane roads
    if lanes >= 2:

        results.append(
            (
                usage,
                edge_id,
                road_type,
                lanes,
                length
            )
        )


# Highest usage first
results.sort(key=lambda x: x[0], reverse=True)


print()
print(
    f"{'Usage':>8} | "
    f"{'Edge ID':<28} | "
    f"{'Type':<22} | "
    f"{'Lanes':>5} | "
    f"{'Length':>10}"
)

print("-" * 85)


for usage, edge_id, road_type, lanes, length in results[:25]:

    print(
        f"{usage:8d} | "
        f"{edge_id:<28} | "
        f"{road_type:<22} | "
        f"{lanes:5d} | "
        f"{length:8.1f} m"
    )


print()
print("Total unique edges used:", len(edge_usage))
print("Multi-lane candidates   :", len(results))

print()
print("Analysis completed.")