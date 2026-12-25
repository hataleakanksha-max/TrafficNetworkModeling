import sumolib


# --------------------------------------------------
# Load network
# --------------------------------------------------

network_file = "network/hadapsar_road.net.xml"

print("Loading road network...")

net = sumolib.net.readNet(network_file)

print("Network loaded successfully!")


# --------------------------------------------------
# Find connected components
# --------------------------------------------------

edges = net.getEdges(withInternal=False)

# Build an undirected adjacency graph
adjacency = {}

for edge in edges:

    from_node = edge.getFromNode().getID()
    to_node = edge.getToNode().getID()

    adjacency.setdefault(from_node, set()).add(to_node)
    adjacency.setdefault(to_node, set()).add(from_node)


# --------------------------------------------------
# Find components using DFS
# --------------------------------------------------

visited = set()
components = []


for node in adjacency:

    if node in visited:
        continue

    stack = [node]
    component = set()

    while stack:

        current = stack.pop()

        if current in visited:
            continue

        visited.add(current)
        component.add(current)

        for neighbor in adjacency.get(current, []):

            if neighbor not in visited:
                stack.append(neighbor)

    components.append(component)


# --------------------------------------------------
# Sort largest first
# --------------------------------------------------

components.sort(
    key=len,
    reverse=True
)


# --------------------------------------------------
# Display results
# --------------------------------------------------

print("\n========== CONNECTIVITY ANALYSIS ==========")

print("Total components:", len(components))

for i, component in enumerate(
    components[:10],
    start=1
):

    print(
        f"Component {i}:",
        len(component),
        "junctions"
    )


# --------------------------------------------------
# Percentage in largest component
# --------------------------------------------------

total_nodes = len(adjacency)

if total_nodes > 0:

    largest = len(components[0])

    percentage = (
        largest / total_nodes
    ) * 100

    print(
        "\nLargest component coverage:",
        round(percentage, 2),
        "%"
    )


print("\n============================================")
print("Connectivity analysis completed!")
print("============================================")