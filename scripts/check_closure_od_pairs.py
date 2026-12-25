import xml.etree.ElementTree as ET
import sumolib

NETWORK = "network/hadapsar_closure.net.xml"
TRIPS = "data/traffic/mixed_trips.xml"

print("Loading closure network...")
net = sumolib.net.readNet(NETWORK)

print("Loading trips...")
tree = ET.parse(TRIPS)
root = tree.getroot()

routable = 0
unroutable = 0
unroutable_trips = []

for trip in root.findall("trip"):

    trip_id = trip.get("id")
    from_id = trip.get("from")
    to_id = trip.get("to")
    vehicle_type = trip.get("type")

    try:
        from_edge = net.getEdge(from_id)
        to_edge = net.getEdge(to_id)

        if vehicle_type == "motorcycle":
            vclass = "motorcycle"
        elif vehicle_type == "bus":
            vclass = "bus"
        elif vehicle_type == "truck":
            vclass = "truck"
        else:
            vclass = "passenger"

        from_edges = [from_edge]
        to_edges = [to_edge]

        # Check directed reachability using edge connectivity.
        reachable = False

        for start in from_edges:
            for end in to_edges:
                if start == end:
                    reachable = True
                    break

                visited = set()
                queue = [start.getToNode()]

                while queue and not reachable:
                    node = queue.pop(0)

                    if node in visited:
                        continue

                    visited.add(node)

                    for edge in node.getOutgoing():

                        if edge == end:
                            reachable = True
                            break

                        if edge.getID() not in visited:
                            queue.append(edge.getToNode())

                if reachable:
                    break

            if reachable:
                break

        if reachable:
            routable += 1
        else:
            unroutable += 1
            unroutable_trips.append(
                (trip_id, from_id, to_id, vehicle_type)
            )

    except Exception:
        unroutable += 1
        unroutable_trips.append(
            (trip_id, from_id, to_id, vehicle_type)
        )

print()
print("=" * 60)
print("        CLOSURE OD CONNECTIVITY CHECK")
print("=" * 60)

print()
print("Total trips      :", len(root.findall("trip")))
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