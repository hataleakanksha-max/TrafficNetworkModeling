import osmnx as ox

file_path = "data/osm/hadapsar_drive.graphml"

print("Loading OSM network...")

G = ox.io.load_graphml(file_path)

nodes = ox.graph_to_gdfs(G, edges=False)

min_x, min_y, max_x, max_y = nodes.total_bounds

print("\n========== OSM BOUNDING BOX ==========")

print("West :", min_x)
print("South:", min_y)
print("East :", max_x)
print("North:", max_y)

print("\nSUMO osmGet format:")
print(f"{min_x},{min_y},{max_x},{max_y}")