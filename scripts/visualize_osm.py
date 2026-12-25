import osmnx as ox
import matplotlib.pyplot as plt

file_path = "data/osm/hadapsar_drive.graphml"

print("Loading OSM network...")

G = ox.io.load_graphml(file_path)

print("Creating network visualization...")

fig, ax = ox.plot_graph(
    G,
    node_size=20,
    edge_linewidth=1,
    show=False,
    close=False
)

output_file = "data/osm/hadapsar_network.png"

plt.savefig(
    output_file,
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("Visualization saved successfully!")
print("Saved to:", output_file)