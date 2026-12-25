import xml.etree.ElementTree as ET
import sumolib
from collections import Counter, deque


NETWORK = "network/hadapsar_final.net.xml"
TRIPS = "data/traffic/mixed_trips.xml"
ROUTES = "data/traffic/mixed_routes.rou.xml"


print("Loading network...")
net = sumolib.net.readNet(NETWORK)

print("Loading traffic demand...")
trip_tree = ET.parse(TRIPS)
trip_root = trip_tree.getroot()
trips = trip_root.findall("trip")

print("Loading routed traffic...")
route_tree = ET.parse(ROUTES)
route_root = route_tree.getroot()


# ---------------------------------------------------------
# Count edge usage
# ---------------------------------------------------------

edge_usage = Counter()

for vehicle in route_root.findall("vehicle"):

    route = vehicle.find("route")

    if route is None:
        continue

    for edge_id in route.get("edges", "").split():
        edge_usage[edge_id] += 1


# ---------------------------------------------------------
# Candidate roads
# ---------------------------------------------------------

candidates = []

for edge_id, usage in edge_usage.items():

    try:
        edge = net.getEdge(edge_id)
    except Exception:
        continue

    # At least 2 lanes
    if edge.getLaneNumber() < 2:
        continue

    # Ignore very short roads
    if edge.getLength() < 50:
        continue

    # Ignore SUMO-created ramp edges
    if "AddedOnRamp" in edge_id or "AddedOffRamp" in edge_id:
        continue

    candidates.append(
        (
            edge_id,
            usage,
            edge.getLaneNumber(),
            edge.getType(),
            edge.getLength()
        )
    )


candidates.sort(reverse=True, key=lambda x: x[1])


# ---------------------------------------------------------
# Connectivity test
# ---------------------------------------------------------

def is_reachable(net, from_id, to_id, closed_edge):

    if from_id == closed_edge or to_id == closed_edge:
        return False

    try:
        from_edge = net.getEdge(from_id)
        to_edge = net.getEdge(to_id)
    except Exception:
        return False

    if from_edge == to_edge:
        return True

    target_node = to_edge.getFromNode()

    visited = set()
    queue = deque([from_edge.getToNode()])

    while queue:

        node = queue.popleft()

        node_id = node.getID()

        if node_id in visited:
            continue

        visited.add(node_id)

        for edge in node.getOutgoing():

            if edge.getID() == closed_edge:
                continue

            if edge.getToNode() == target_node:
                return True

            if edge.getToNode().getID() not in visited:
                queue.append(edge.getToNode())

    return False


# ---------------------------------------------------------
# Test candidates
# ---------------------------------------------------------

results = []

print()
print("=" * 90)
print("TESTING ROAD CLOSURE CANDIDATES")
print("=" * 90)
print()

for index, candidate in enumerate(candidates, start=1):

    edge_id, usage, lanes, edge_type, length = candidate

    routable = 0

    for trip in trips:

        from_id = trip.get("from")
        to_id = trip.get("to")

        if is_reachable(net, from_id, to_id, edge_id):
            routable += 1

    unroutable = len(trips) - routable
    connectivity = (routable / len(trips)) * 100

    results.append(
        (
            connectivity,
            usage,
            edge_id,
            lanes,
            edge_type,
            length,
            routable,
            unroutable
        )
    )

    print(
        f"{index:2d}. {edge_id:35s} "
        f"| usage: {usage:3d} "
        f"| connected: {routable:3d}/750 "
        f"| connectivity: {connectivity:6.2f}%"
    )


# ---------------------------------------------------------
# Rank results
# ---------------------------------------------------------

results.sort(
    key=lambda x: (x[0], x[1]),
    reverse=True
)


print()
print("=" * 90)
print("BEST CLOSURE CANDIDATES")
print("=" * 90)
print()

print(
    "Rank | Edge | Usage | Lanes | Connectivity | "
    "Routable | Unroutable | Type"
)

print("-" * 100)

for rank, result in enumerate(results, start=1):

    connectivity, usage, edge_id, lanes, edge_type, length, routable, unroutable = result

    print(
        f"{rank:4d} | "
        f"{edge_id:35s} | "
        f"{usage:5d} | "
        f"{lanes:5d} | "
        f"{connectivity:11.2f}% | "
        f"{routable:7d} | "
        f"{unroutable:10d} | "
        f"{edge_type}"
    )


print()
print("Analysis completed.")