import xml.etree.ElementTree as ET
import sumolib

NETWORK = "network/candidate_157425747.net.xml"
TRIPS = "data/traffic/mixed_trips.xml"

print("Loading candidate closure network...")
net = sumolib.net.readNet(NETWORK)

print("Loading trips...")
tree = ET.parse(TRIPS)
root = tree.getroot()
trips = root.findall("trip")

routable = 0
unroutable = 0
unroutable_trips = []

for trip in trips:

    trip_id = trip.get("id")
    from_id = trip.get("from")
    to_id = trip.get("to")

    try:
        from_edge = net.getEdge(from_id)
        to_edge = net.getEdge(to_id)

        if from_edge == to_edge:
            reachable = True
        else:
            reachable = False
            visited = set()
            queue = [from_edge.getToNode()]

            while queue and not reachable:

                node = queue.pop(0)

                node_id = node.getID()

                if node_id in visited:
                    continue

                visited.add(node_id)

                for edge in node.getOutgoing():

                    if edge == to_edge:
                        reachable = True
                        break

                    if edge.getToNode().getID() not in visited:
                        queue.append(edge.getToNode())

        if reachable:
            routable += 1
        else:
            unroutable += 1
            unroutable_trips.append(
                (trip_id, from_id, to_id, trip.get("type"))
            )

    except Exception:
        unroutable += 1
        unroutable_trips.append(
            (trip_id, from_id, to_id, trip.get("type"))
        )

print()
print("=" * 60)
print("       CANDIDATE CLOSURE OD CONNECTIVITY")
print("=" * 60)

print()
print("Total trips      :", len(trips))
print("Routable trips   :", routable)
print("Unroutable trips :", unroutable)

print()
print("Sample unroutable trips:")
print("-" * 80)

for trip in unroutable_trips[:20]:
    print(
        trip[0],
        "| from:", trip[1],
        "| to:", trip[2],
        "| type:", trip[3]
    )

print()
print("Check completed.")
