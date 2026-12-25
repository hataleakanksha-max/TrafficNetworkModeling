import sumolib

NETWORK = "network/hadapsar_final.net.xml"

net = sumolib.net.readNet(NETWORK)

start = net.getEdge("384667639")

print("Starting detour edge:", start.getID())
print("Starting TO node:", start.getToNode().getID())

print()
print("Reachable edges from detour:")
print("-" * 70)

seen = set()
queue = [start.getToNode()]

while queue and len(seen) < 50:

    node = queue.pop(0)

    for edge in node.getOutgoing():

        edge_id = edge.getID()

        if edge_id in seen:
            continue

        seen.add(edge_id)

        print(
            edge_id,
            "|",
            edge.getType(),
            "|",
            edge.getLaneNumber(),
            "lanes |",
            round(edge.getLength(), 1),
            "m"
        )

        queue.append(edge.getToNode())

print()
print("Total reachable edges inspected:", len(seen))