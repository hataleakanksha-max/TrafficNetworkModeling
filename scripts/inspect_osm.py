import osmnx as ox

file_path = "data/osm/hadapsar_drive.graphml"

print("Loading OSM network...")

G = ox.io.load_graphml(file_path)

print("\n========== NETWORK SUMMARY ==========")

print("Nodes:", len(G.nodes))
print("Edges:", len(G.edges))

print("\n========== SAMPLE ROAD DATA ==========")

# Display information about the first 5 roads
for i, (u, v, key, data) in enumerate(G.edges(keys=True, data=True)):

    print(f"\nRoad {i + 1}")
    print("From:", u)
    print("To:", v)

    print("Name:", data.get("name"))
    print("Highway:", data.get("highway"))
    print("Lanes:", data.get("lanes"))
    print("Max Speed:", data.get("maxspeed"))
    print("One Way:", data.get("oneway"))

    if i == 4:
        break

print("\nInspection completed!")