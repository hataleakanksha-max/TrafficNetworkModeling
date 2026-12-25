import os
import osmnx as ox

print("OSMnx version:", ox.__version__)
print("Downloading road network...")

place = "Hadapsar, Pune, Maharashtra, India"

G = ox.graph.graph_from_place(
    place,
    network_type="drive"
)

print("Download completed!")
print("Nodes:", len(G.nodes))
print("Edges:", len(G.edges))

# Create output directory
output_dir = "data/osm"
os.makedirs(output_dir, exist_ok=True)

# Save the network
output_file = os.path.join(output_dir, "hadapsar_drive.graphml")

ox.io.save_graphml(G, output_file)

print("Network saved successfully!")
print("Saved to:", output_file)