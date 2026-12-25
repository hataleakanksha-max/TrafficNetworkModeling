import xml.etree.ElementTree as ET
import sumolib
from collections import deque


NETWORK = "network/hadapsar_final.net.xml"
TRIPS = "data/traffic/mixed_trips.xml"

CLOSED_EDGE = "23027929#3"


print("Loading network...")
net = sumolib.net.readNet(NETWORK)

print("Loading trips...")
tree = ET.parse(TRIPS)
root = tree.getroot()
trips = root.findall("trip")


def is_reachable(from_id, to_id):

    if from_id == CLOSED_EDGE or to_id == CLOSED_EDGE:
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

            if edge.getID() == CLOSED_EDGE:
                continue

            if edge.getToNode() == target_node:
                return True

            next_id = edge.getToNode().getID()

            if next_id not in visited:
                queue.append(edge.getToNode())

    return False


routable = 0
unroutable = 0
unroutable_trips = []


for trip in trips:

    if is_reachable(
        trip.get("from"),
        trip.get("to")
    ):
        routable += 1

    else:
        unroutable += 1

        unroutable_trips.append(
            (
                trip.get("id"),
                trip.get("from"),
                trip.get("to"),
                trip.get("type")
            )
        )


print()
print("=" * 80)
print("CLOSURE DIAGNOSTIC")
print("=" * 80)

print()
print("Closed edge      :", CLOSED_EDGE)
print("Total trips      :", len(trips))
print("Routable trips   :", routable)
print("Unroutable trips :", unroutable)

print()
print("Unroutable trips:")
print("-" * 80)

for trip in unroutable_trips:

    print(
        trip[0],
        "| from:", trip[1],
        "| to:", trip[2],
        "| type:", trip[3]
    )

print()
print("Diagnostic completed.")